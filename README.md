<p align="center">
  <img src="logo.png" alt="Logo Currículo x Vaga" width="140">
</p>

# Currículo x Vaga — Analisador de Currículos com IA

Uma aplicação web desenvolvida em Python que utiliza Inteligência Artificial para comparar um currículo (em formato PDF) com a descrição de uma vaga de emprego, gerando uma análise estratégica focada em sistemas **ATS (Applicant Tracking Systems)** e sugestões práticas de otimização.

> 💡 **100% Gratuito:** todo o projeto — do desenvolvimento local ao deploy online — utiliza ferramentas open-source e API com camada gratuita (Free Tier), sem exigir cadastro de cartão de crédito.

---

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Funcionalidades](#-funcionalidades)
- [Como Funciona (Arquitetura)](#-como-funciona-arquitetura)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Pré-requisitos](#-pré-requisitos)
- [Como Rodar Localmente](#-como-rodar-localmente)
- [Como Publicar Online (Streamlit Cloud)](#-como-publicar-online-streamlit-cloud)
- [Solução de Problemas Comuns (Troubleshooting)](#-solução-de-problemas-comuns-troubleshooting)
- [Segurança e Privacidade](#-segurança-e-privacidade)
- [Roadmap / Melhorias Futuras](#-roadmap--melhorias-futuras)
- [Licença](#-licença)

---

## 🎯 Sobre o Projeto

Muitos currículos são descartados antes mesmo de chegarem a um recrutador humano por não passarem pelos filtros automáticos de **ATS (Applicant Tracking Systems)** — geralmente por falta de palavras-chave ou desalinhamento com a descrição da vaga.

O **Currículo x Vaga** resolve esse problema de forma simples e rápida: você envia o seu currículo em PDF, cola a descrição da vaga desejada e recebe um diagnóstico completo feito por IA mostrando exatamente o que destacar e o que melhorar.

---

## ✨ Funcionalidades

- **Upload de Currículo em PDF:** leitura e extração automática de texto de múltiplas páginas usando `pypdf`.
- **Comparação Direta com a Vaga:** cruzamento inteligente entre experiências, projetos, formação e habilidades do currículo versus requisitos da vaga.
- **Relatório Estruturado com IA:**
  - 📊 **Nota de Compatibilidade (0% a 100%):** pontuação estimada de match com justificativa objetiva.
  - ✅ **Pontos Fortes:** requisitos e competências da vaga que o currículo já atende bem.
  - ⚠️ **O que Falta / Lacunas:** habilidades técnicas, ferramentas ou palavras-chave ausentes (foco em ATS).
  - 💡 **Sugestões Práticas de Melhoria:** recomendações diretas e exemplos de reescrita para aumentar as chances de entrevista.
- **Suporte Duplo de Chaves de API:** funciona tanto com `.streamlit/secrets.toml` quanto com arquivo `.env`, facilitando o uso local e na nuvem.
- **Tratamento de Erros Amigável:** avisos claros caso faltem campos obrigatórios, a chave da API não seja encontrada ou o PDF não contenha texto selecionável (ex.: PDF digitalizado como imagem).

---

## ⚙️ Como Funciona (Arquitetura)

O fluxo de execução da aplicação segue 4 etapas principais:

1. **Entrada de Dados (`app.py`):** o usuário envia o arquivo `.pdf` pelo componente `st.file_uploader` e cola a descrição da vaga no `st.text_area`.
2. **Extração de Texto (`utils/pdf_reader.py`):** a biblioteca `pypdf` percorre todas as páginas do arquivo enviado em memória e extrai o texto bruto do currículo.
3. **Análise com IA (`utils/ai_analyzer.py`):** o texto do currículo e a descrição da vaga são inseridos em um prompt estruturado e enviados para a API gratuita do Google Gemini (`google-genai`).
4. **Exibição do Resultado (`app.py`):** a resposta da IA retorna em formato Markdown e é renderizada na tela de forma limpa e organizada.

---

## 🛠️ Tecnologias Utilizadas

| Tecnologia | Função no Projeto | Custo |
|---|---|---|
| **Python 3.13+** | Linguagem principal de desenvolvimento | Gratuito |
| **Streamlit** | Interface web interativa e hospedagem em nuvem | Gratuito |
| **pypdf** | Leitura e extração de texto de arquivos PDF | Gratuito |
| **Google Gemini API (`google-genai`)** | Motor de IA para análise e comparação (Free Tier) | Gratuito |
| **python-dotenv** | Carregamento de variáveis de ambiente locais (`.env`) | Gratuito |

---

## 📁 Estrutura do Projeto

```text
curriculo-vs-vaga/
├── .streamlit/
│   └── secrets.toml        # Chave da API para o Streamlit (NÃO subir para o GitHub)
├── utils/
│   ├── __init__.py         # Define a pasta utils como um pacote Python
│   ├── ai_analyzer.py      # Lógica de integração e prompt para a API do Gemini
│   └── pdf_reader.py       # Funções de leitura e extração de texto do PDF
├── .env.example            # Modelo de configuração da chave da API
├── .gitignore              # Lista de arquivos/pastas ignorados pelo Git
├── app.py                  # Interface principal da aplicação em Streamlit
├── LICENSE                 # Licença do projeto
├── logo.png                # Logo do projeto
├── README.md               # Documentação completa do projeto
└── requirements.txt        # Lista de dependências Python
```

### Papel de cada arquivo principal

- **`app.py`:** ponto de entrada da aplicação. Constrói a interface visual, gerencia o botão de análise, o spinner de carregamento e a exibição dos resultados.
- **`utils/pdf_reader.py`:** isola a lógica de leitura de PDFs usando `pypdf`, garantindo que o código fique modular e fácil de manter.
- **`utils/ai_analyzer.py`:** centraliza a comunicação com a API do Gemini, leitura segura da chave (`st.secrets` ou `.env`) e construção do prompt de recrutador técnico/ATS.
- **`.streamlit/secrets.toml`:** armazena localmente a sua chave da API no formato nativo do Streamlit.
- **`.env.example`:** serve como guia de quais variáveis de ambiente o projeto precisa para rodar.
- **`requirements.txt`:** permite instalar todas as bibliotecas necessárias com um único comando.
- **`logo.png`:** identidade visual usada no cabeçalho da aplicação e no topo deste README.

> As pastas `.venv/`, `.git/` e `utils/__pycache__/` existem apenas localmente para ambiente virtual, controle de versão e cache do Python, sendo ignoradas pelo `.gitignore`.

---

## 💻 Pré-requisitos

Antes de começar, você vai precisar de:

- **Python 3.13 ou superior** instalado na máquina.
- **Git** instalado (opcional, para clonar o repositório).
- Uma conta gratuita no **[Google AI Studio](https://aistudio.google.com/app/apikey)** para gerar sua `GEMINI_API_KEY`.

---

## 🚀 Como Rodar Localmente

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/curriculo-vs-vaga.git
cd curriculo-vs-vaga
```

### 2. Crie e ative o ambiente virtual

**No Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**No Windows (CMD):**

```cmd
python -m venv .venv
.\.venv\Scripts\activate.bat
```

**No Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure sua chave gratuita do Gemini

Acesse o **[Google AI Studio](https://aistudio.google.com/app/apikey)** e clique em **Get API key** para gerar uma chave gratuita. Depois, escolha uma das opções abaixo:

#### Opção A — Via `.streamlit/secrets.toml` (Recomendado)

Crie a pasta `.streamlit` na raiz do projeto, crie o arquivo `secrets.toml` dentro dela e adicione:

```toml
GEMINI_API_KEY = "sua_chave_gratuita_aqui"
```

#### Opção B — Via `.env`

Copie o arquivo `.env.example`, renomeie a cópia para `.env` e preencha:

```env
GEMINI_API_KEY=sua_chave_gratuita_aqui
```

### 5. Execute a aplicação

```bash
streamlit run app.py
```

O navegador abrirá automaticamente em `http://localhost:8501`.

> Se o comando `streamlit` não for reconhecido, use `python -m streamlit run app.py`.

---

## ☁️ Como Publicar Online (Streamlit Cloud)

Você pode colocar este app no ar gratuitamente para compartilhar no seu portfólio ou LinkedIn:

1. Suba o projeto para um repositório **público** no seu GitHub (confirme antes que `.streamlit/secrets.toml`, `.env` e `.venv/` estão listados no `.gitignore`, e que `logo.png` foi enviado junto).
2. Acesse o **[Streamlit Community Cloud](https://share.streamlit.io/)** e faça login com sua conta do GitHub.
3. Clique em **New app**, selecione o repositório `curriculo-vs-vaga` e defina `app.py` como o arquivo principal (*Main file path*).
4. Clique em **Advanced settings**, vá em **Secrets** e cole:

```toml
GEMINI_API_KEY = "sua_chave_gratuita_aqui"
```

5. Clique em **Deploy!** e aguarde alguns instantes até o link público ficar disponível.

---

## 🔧 Solução de Problemas Comuns (Troubleshooting)

| Problema | Causa provável | Solução |
|---|---|---|
| **Chave da API não encontrada** | Nome errado ou arquivo fora do lugar | Verifique se o nome é exatamente `GEMINI_API_KEY` (em maiúsculas) em `.streamlit/secrets.toml` ou `.env`. |
| **PDF retorna texto vazio** | PDF escaneado como imagem | O `pypdf` extrai texto apenas de PDFs digitais (Word, Google Docs, Canva com texto). PDFs escaneados não possuem camada de texto. |
| **`streamlit` não reconhecido** | Ambiente virtual não ativado | Certifique-se de que o `.venv` está ativado (prefixo `(.venv)` no terminal) antes de rodar. |
| **Limite de requisições atingido (429)** | Quota do free tier excedida | Aguarde alguns segundos/minutos e tente novamente. |
| **Erro 404 / modelo não encontrado** | Modelo descontinuado para novas chaves | Atualize o `google-genai` (`pip install --upgrade "google-genai>=2.3.0"`) e use um modelo disponível no free tier, como `gemini-3.5-flash-lite`. |
| **Logo não aparece** | Arquivo ausente ou nome diferente | Confirme que a imagem está na raiz do projeto com o nome exato `logo.png`. |

---

## 🔒 Segurança e Privacidade

- **Nunca envie** os arquivos `.streamlit/secrets.toml` ou `.env` com sua chave real para repositórios públicos no GitHub.
- Caso sua chave seja exposta acidentalmente, **revogue-a imediatamente** no Google AI Studio e gere uma nova.
- Os currículos enviados na interface são processados **apenas em memória** durante a análise e não são salvos em disco ou banco de dados.

---

## 🗺️ Roadmap / Melhorias Futuras

- [ ] Permitir exportar o relatório de análise em formato PDF ou Markdown.
- [ ] Adicionar suporte a leitura de currículos em `.docx`.
- [ ] Incluir gráficos visuais de compatibilidade (ex.: barra de progresso para a nota de match).
- [ ] Salvar histórico temporário de análises na sessão atual (`st.session_state`).

---

## 📝 Licença

Este projeto é distribuído sob licença de código aberto. Consulte o arquivo `LICENSE` para mais informações.