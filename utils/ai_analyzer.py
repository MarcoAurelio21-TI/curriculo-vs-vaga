"""
Módulo responsável por analisar o currículo usando a API gratuita do Google Gemini.

Carrega a chave GEMINI_API_KEY de duas formas:
1. Variável de ambiente (.env local, via python-dotenv).
2. st.secrets (Streamlit Community Cloud).

Usa o SDK oficial google-genai com modelo gratuito do free tier.
Modelo padrão: gemini-3.5-flash-lite (substituto oficial do gemini-2.5-flash,
que foi descontinuado para novas contas).
"""

import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from google import genai

# ---------------------------------------------------------------------------
# Carregamento do .env com caminho EXPLÍCITO.
#
# No Python 3.13 + Streamlit, o load_dotenv() sem argumentos deixa de
# encontrar o arquivo .env porque o diretório de trabalho muda durante a
# execução. Usamos o caminho absoluto da raiz do projeto (pasta que contém
# o app.py) para garantir que o .env seja sempre localizado.
# ---------------------------------------------------------------------------
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

# Modelo estável do free tier (GA). Substitui o gemini-2.5-flash,
# que retorna 404 para chaves novas.
MODELO_PADRAO = "gemini-3.5-flash-lite"


def _obter_api_key() -> str:
    """
    Obtém a chave GEMINI_API_KEY tentando primeiro o .env e depois st.secrets.

    Raises
    ------
    RuntimeError
        Se a chave não for encontrada em nenhuma das fontes.
    """
    # 1) Tenta variável de ambiente (local, via .env)
    api_key = os.getenv("GEMINI_API_KEY")

    # 2) Tenta st.secrets (Streamlit Community Cloud) apenas se streamlit estiver disponível
    if not api_key:
        try:
            import streamlit as st  # import local para evitar dependência circular

            if "GEMINI_API_KEY" in st.secrets:
                api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            # Streamlit pode não estar disponível ou secrets não configurado
            pass

    if not api_key:
        raise RuntimeError(
            "Chave GEMINI_API_KEY não encontrada. "
            "Crie um arquivo .env com GEMINI_API_KEY=... localmente "
            "ou configure em Settings > Secrets no Streamlit Community Cloud."
        )

    return api_key


def _montar_prompt(texto_curriculo: str, descricao_vaga: str) -> str:
    """
    Monta o prompt estruturado enviado ao modelo.
    """
    return f"""Você é um recrutador técnico especialista em sistemas ATS (Applicant Tracking Systems)
e em análise de currículos. Sua tarefa é comparar o currículo abaixo com a descrição da vaga
e produzir uma análise objetiva, em português do Brasil, formatada em Markdown.

=========================
CURRÍCULO DO CANDIDATO
=========================
{texto_curriculo}

=========================
DESCRIÇÃO DA VAGA
=========================
{descricao_vaga}

=========================
INSTRUÇÕES DE SAÍDA
=========================
Retorne EXATAMENTE as quatro seções abaixo, nesta ordem, usando cabeçalhos Markdown (##):

## 1. Nota de Compatibilidade
Informe uma porcentagem de 0% a 100% (ex.: **75%**) e, em 2-4 frases, justifique
brevemente por que chegou a essa nota, considerando requisitos técnicos, senioridade
e aderência geral.

## 2. Pontos Fortes
Liste com bullets os requisitos da vaga que o currículo já atende claramente.
Seja específico (cite tecnologias, experiências ou palavras-chave encontradas).

## 3. O que Falta / Lacunas
Liste com bullets as habilidades técnicas, experiências ou palavras-chave da vaga
que NÃO aparecem no currículo. Foque em itens relevantes para ATS
(ex.: "não menciona Kubernetes", "não cita experiência com liderança de equipe").
Se não houver lacunas relevantes, diga isso explicitamente.

## 4. Sugestões Práticas de Melhoria
Liste de 3 a 6 sugestões acionáveis. Sempre que possível, mostre um exemplo
de frase reescrita (antes/depois) para melhorar o currículo e aumentar o match
com a vaga. Evite sugestões genéricas — prefira exemplos concretos baseados no
conteúdo real do currículo e da vaga.

Regras adicionais:
- Não invente experiências que não estão no currículo.
- Seja direto e objetivo, sem floreios.
- Use Markdown (títulos, bullets, negrito) para boa legibilidade.
"""


def analisar_curriculo(
    texto_curriculo: str,
    descricao_vaga: str,
    modelo: Optional[str] = None,
) -> str:
    """
    Envia currículo + descrição da vaga para o Google Gemini e retorna a análise em Markdown.

    Parâmetros
    ----------
    texto_curriculo : str
        Texto extraído do PDF do currículo.
    descricao_vaga : str
        Descrição da vaga colada pelo usuário.
    modelo : str | None
        Nome do modelo (padrão: gemini-3.5-flash-lite do free tier).

    Retorna
    -------
    str
        Análise completa em Markdown.

    Raises
    ------
    RuntimeError
        Em caso de chave ausente, limite de requisições ou falha da API.
    """
    if not texto_curriculo.strip():
        raise ValueError("O texto do currículo está vazio.")
    if not descricao_vaga.strip():
        raise ValueError("A descrição da vaga está vazia.")

    api_key = _obter_api_key()
    nome_modelo = modelo or MODELO_PADRAO

    try:
        client = genai.Client(api_key=api_key)
        prompt = _montar_prompt(texto_curriculo, descricao_vaga)

        resposta = client.models.generate_content(
            model=nome_modelo,
            contents=prompt,
        )

        texto_resposta = (getattr(resposta, "text", None) or "").strip()

        if not texto_resposta:
            raise RuntimeError(
                "A IA não retornou conteúdo. Tente novamente ou verifique o modelo configurado."
            )

        return texto_resposta

    except RuntimeError:
        raise
    except Exception as exc:
        mensagem = str(exc).lower()

        # Tratamento amigável para limites e erros comuns do free tier
        if "429" in mensagem or "rate" in mensagem or "quota" in mensagem:
            raise RuntimeError(
                "Limite de requisições da API gratuita atingido. "
                "Aguarde alguns minutos e tente novamente."
            ) from exc

        if "api key" in mensagem or "unauthorized" in mensagem or "permission" in mensagem:
            raise RuntimeError(
                "Chave GEMINI_API_KEY inválida ou sem permissão. "
                "Verifique o valor configurado no .env ou em Secrets."
            ) from exc

        if "not found" in mensagem and "model" in mensagem:
            raise RuntimeError(
                f"Modelo '{nome_modelo}' não encontrado ou indisponível no free tier. "
                "Tente usar 'gemini-3.5-flash-lite' (modelo estável do free tier)."
            ) from exc

        raise RuntimeError(f"Erro ao chamar a API Gemini: {exc}") from exc