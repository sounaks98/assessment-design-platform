"""Document rendering ports for PDF, DOCX, HTML, and math-aware templates (placeholder)."""


class DocumentRenderer:
    async def render_html(self, template_id: str, context: dict) -> str:
        raise NotImplementedError("Document rendering not implemented.")

    async def render_pdf(self, template_id: str, context: dict) -> bytes:
        raise NotImplementedError("PDF rendering not implemented.")