"""
Interface principal em Streamlit para o projeto "Currículo x Vaga".

Fluxo:
1. Upload do currículo em PDF.
2. Colar da descrição da vaga.
3. Clique em "Analisar Currículo".
4. Extração do texto (utils.pdf_reader) + análise com IA (utils.ai_analyzer).
5. Exibição do resultado em Markdown.
"""

import streamlit as st

from utils.pdf_reader import extrair_texto_pdf
from utils.ai_analyzer import analisar_curriculo

# ---------------------------------------------------------------------------
# Configuração da página (usa a logo como ícone da aba do navegador)
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Currículo x Vaga",
    page_icon="logo.png",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# CSS leve para reforçar o dark mode e alinhar o cabeçalho
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
        .block-container { padding-top: 2rem; }
        .stButton > button { width: 100%; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Cabeçalho com a logo ao lado do título
# ---------------------------------------------------------------------------
col_logo, col_titulo = st.columns([1, 4], vertical_alignment="center")

with col_logo:
    st.image("logo.png", width=95)

with col_titulo:
    st.title("Currículo x Vaga")

st.markdown(
    "Envie seu currículo em **PDF** e cole a descrição da vaga. "
    "A IA vai estimar sua **compatibilidade (match)**, listar **pontos fortes**, "
    "apontar **lacunas/palavras-chave ausentes (foco em ATS)** e sugerir "
    "**melhorias práticas** no seu currículo."
)
st.caption("Projeto 100% gratuito — pypdf + Streamlit + Google Gemini (free tier).")

st.divider()

# ---------------------------------------------------------------------------
# Entradas do usuário
# ---------------------------------------------------------------------------
arquivo_pdf = st.file_uploader(
    "1) Envie seu currículo em PDF",
    type=["pdf"],
    help="Apenas arquivos .pdf com texto selecionável (não escaneado como imagem).",
)

descricao_vaga = st.text_area(
    "2) Cole aqui a descrição da vaga",
    height=220,
    placeholder=(
        "Ex.:\n"
        "Buscamos Desenvolvedor(a) Python Pleno...\n"
        "Requisitos: Python, Django, PostgreSQL, Docker, AWS...\n"
        "Diferenciais: Kubernetes, CI/CD, testes automatizados..."
    ),
)

analisar = st.button("🚀 Analisar Currículo", type="primary")

# ---------------------------------------------------------------------------
# Fluxo de análise
# ---------------------------------------------------------------------------
if analisar:
    # Validação básica
    if arquivo_pdf is None:
        st.warning("⚠️ Envie um currículo em PDF antes de continuar.")
        st.stop()

    if not descricao_vaga or not descricao_vaga.strip():
        st.warning("⚠️ Cole a descrição da vaga antes de continuar.")
        st.stop()

    # Extração do texto do PDF
    try:
        with st.spinner("Lendo o PDF..."):
            texto_curriculo = extrair_texto_pdf(arquivo_pdf.getvalue())
    except ValueError as exc:
        st.error(f"❌ Problema ao ler o PDF: {exc}")
        st.stop()
    except Exception as exc:  # noqa: BLE001
        st.error(f"❌ Erro inesperado ao ler o PDF: {exc}")
        st.stop()

    # Análise com IA
    try:
        with st.spinner("Analisando com IA..."):
            resultado = analisar_curriculo(texto_curriculo, descricao_vaga)
    except RuntimeError as exc:
        st.error(f"❌ {exc}")
        st.stop()
    except ValueError as exc:
        st.error(f"❌ {exc}")
        st.stop()
    except Exception as exc:  # noqa: BLE001
        st.error(f"❌ Erro inesperado ao chamar a IA: {exc}")
        st.stop()

    # Exibição do resultado
    st.divider()
    st.subheader("📊 Resultado da Análise")
    st.markdown(resultado)

    # Expander opcional com o texto extraído (útil para debug)
    with st.expander("🔍 Ver texto extraído do PDF"):
        st.text(texto_curriculo)

# ---------------------------------------------------------------------------
# Rodapé
# ---------------------------------------------------------------------------
st.divider()
st.caption(
    "Feito com Streamlit, pypdf e Google Gemini (free tier). "
    "Nenhum dado é armazenado — o PDF é processado em memória."
)