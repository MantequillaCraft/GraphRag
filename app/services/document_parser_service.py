import re
import unicodedata
import fitz
from fastapi import UploadFile, HTTPException


class DocumentParserService:
    async def parse_upload_file(self, file: UploadFile):
        await file.seek(0)
        content = await file.read()

        FILE_TYPE = {
            "text/plain": self._parse_text,
            "text/markdown": self._parse_md,
            "application/pdf": self._parse_pdf,
        }

        parser = FILE_TYPE.get(file.content_type)
        if not parser:
            raise HTTPException(status_code=400, detail="Unsupported file type")

        return parser(content)

    def _text_cleaner(self, text: str, is_markdown: bool = False) -> str:
        text = unicodedata.normalize("NFKC", text)
        text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)

        if not is_markdown:
            text = re.sub(r"(?<![.\n:;!?•\-])\n(?!\n)", " ", text)

        text = re.sub(r"\n{3,}", "\n\n", text)
        text = re.sub(r"[ \t]+", " ", text)
        text = "\n".join(line.strip() for line in text.split("\n"))
        text = re.sub(r"\s+([.,;:!?])", r"\1", text)
        text = text.strip()

        return text

    def _parse_text(self, content: bytes):
        text = content.decode()
        return self._text_cleaner(text=text)

    def _parse_md(self, content: bytes):
        text = content.decode()
        return self._text_cleaner(text=text, is_markdown=True)

    def _parse_pdf(self, content: bytes):
        doc = fitz.open(stream=content, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return self._text_cleaner(text=text)


service = DocumentParserService()
