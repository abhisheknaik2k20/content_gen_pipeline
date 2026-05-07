import re
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN


class PresentationBuilder:
    """Builds and saves a .pptx file from structured content."""

    def __init__(self, output_filename: str = 'output.pptx'):
        self.output_filename = output_filename
        self.prs = Presentation()

    def _add_markdown_runs(self, para, text: str, font_size):
        """
        Parse **bold** markers in *text* and add properly-formatted runs to *para*.
        Odd-indexed segments (captured groups) are rendered bold.
        """
        parts = re.split(r'\*\*(.+?)\*\*', text)
        for idx, part in enumerate(parts):
            if not part:
                continue
            run = para.add_run()
            run.text = part
            run.font.size = Pt(font_size)
            run.font.bold = (idx % 2 == 1)

    def add_title_slide(self, title: str, subtitle: str):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[0])
        slide.shapes.title.text = title
        slide.placeholders[1].text = subtitle

    def add_content_slide(self, title: str, bullets: list):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[1])
        slide.shapes.title.text = title

        tf = slide.placeholders[1].text_frame
        tf.clear()

        for i, bullet in enumerate(bullets):
            para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            self._add_markdown_runs(para, bullet, font_size=18)

    def add_closing_slide(self, title: str = "Thank You"):
        slide = self.prs.slides.add_slide(self.prs.slide_layouts[0])
        slide.shapes.title.text = title
        slide.placeholders[1].text = ""

    def build_from_content(self, content: dict):
        self.add_title_slide(
            title=content.get('title', 'Presentation'),
            subtitle=content.get('subtitle', '')
        )
        for slide_data in content.get('slides', []):
            self.add_content_slide(
                title=slide_data.get('title', ''),
                bullets=slide_data.get('bullets', [])
            )
        self.add_closing_slide()

    def save(self) -> str:
        self.prs.save(self.output_filename)
        print(f"[PresentationBuilder] Saved: {self.output_filename}")
        return self.output_filename