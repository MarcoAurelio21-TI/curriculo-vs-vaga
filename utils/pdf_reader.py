"""
Módulo responsável por extrair texto de arquivos PDF.

Utiliza a biblioteca open-source pypdf (100% gratuita).
"""

from io import BytesIO
from typing import Union

from pypdf import PdfReader


def extrair_texto_pdf(arquivo_pdf: Union[bytes, BytesIO, str]) -> str:
    """
    Extrai todo o texto de um arquivo PDF.

    Parâmetros
    ----------
    arquivo_pdf : bytes | BytesIO | str
        Pode ser:
        - bytes do conteúdo do PDF (ex.: `uploaded_file.getvalue()` do Streamlit);
        - um objeto BytesIO;
        - um caminho (str) para um PDF no disco local.

    Retorna
    -------
    str
        Texto concatenado de todas as páginas do PDF.

    Raises
    ------
    ValueError
        Se o PDF não contiver texto selecionável (ex.: PDF escaneado como imagem)
        ou se o arquivo não puder ser lido.
    """
    try:
        # Normaliza a entrada para um stream compatível com PdfReader
        if isinstance(arquivo_pdf, bytes):
            stream = BytesIO(arquivo_pdf)
        elif isinstance(arquivo_pdf, BytesIO):
            stream = arquivo_pdf
        elif isinstance(arquivo_pdf, str):
            stream = arquivo_pdf  # pypdf aceita caminho direto
        else:
            raise ValueError(
                "Tipo de arquivo inválido. Esperado: bytes, BytesIO ou caminho (str)."
            )

        reader = PdfReader(stream)

        if len(reader.pages) == 0:
            raise ValueError("O PDF enviado não possui páginas.")

        textos = []
        for i, page in enumerate(reader.pages, start=1):
            try:
                conteudo = page.extract_text() or ""
            except Exception:
                conteudo = ""
            textos.append(conteudo)

        texto_final = "\n".join(textos).strip()

        if not texto_final:
            raise ValueError(
                "Não foi possível extrair texto do PDF. "
                "Ele pode ser um PDF escaneado (apenas imagem) ou conter apenas gráficos. "
                "Tente enviar um PDF com texto selecionável."
            )

        return texto_final

    except ValueError:
        # Repassa erros amigáveis já tratados
        raise
    except Exception as exc:
        raise ValueError(
            f"Erro ao ler o PDF: {exc}. Verifique se o arquivo está corrompido ou protegido."
        ) from exc