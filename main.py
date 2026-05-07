from google import genai
from dotenv import load_dotenv
import os
import json
from presentation import PresentationBuilder

class MakeAPIRequest:
    def __init__(self):
        load_dotenv()
        try:
            self.client = genai.Client(api_key=os.environ.get('GEMINI_API_KEY'))
        except ValueError as error:
            print(f"[APIClient] Initialization error: {error}")
            self.client = None

    def make_api_call(self, req: str = '') -> str | None:
        """Send a prompt to Gemini and return the raw text response."""
        if not self.client:
            print("[APIClient] Client is not initialized.")
            return None
        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=req
            )
            return response.text
        except Exception as error:
            print(f"[APIClient] API call error: {error}")
            return None

    def request_ppt_content(self, user_request: str) -> dict | None:
        """
        Ask Gemini to generate structured PPT content based on the user's request.
        Returns a dict with keys: title, subtitle, slides (list of dicts with title + bullets).
        """
        prompt = f"""
You are a presentation assistant. The user wants a PowerPoint presentation about the following topic:

\"{user_request}\"

Return ONLY a valid JSON object (no markdown, no explanation) with this exact structure:
{{
  "title": "Main Presentation Title",
  "subtitle": "A short subtitle or tagline",
  "slides": [
    {{
      "title": "Slide Title",
      "bullets": ["Point one", "Point two", "Point three"]
    }}
  ]
}}

Generate 4 to 6 content slides. Each slide should have 3-5 bullet points. Keep each bullet concise (under 15 words).
"""
        raw = self.make_api_call(req=prompt)
        if not raw:
            return None

        try:
            clean = raw.strip().removeprefix("```json").removeprefix("```").removesuffix("```").strip()
            return json.loads(clean)
        except json.JSONDecodeError as e:
            print(f"[APIClient] Failed to parse JSON response: {e}")
            print(f"[APIClient] Raw response was:\n{raw}")
            return None
        


def main():
    user_request = input("Enter your presentation topic: ").strip()
    if not user_request:
        print("No topic provided. Exiting.")
        return
 
    # Step 1: Fetch structured content from Gemini
    print("\n[main] Requesting content from Gemini...")
    api = MakeAPIRequest()
    content = api.request_ppt_content(user_request)
 
    if not content:
        print("[main] Failed to get valid content. Exiting.")
        return
 
    print(f"[main] Content received — Title: \"{content.get('title')}\"")
 
    # Step 2: Build and save the presentation
    safe_name = "_".join(user_request.lower().split()[:5])  # short filename
    output_file = f"{safe_name}.pptx"
 
    builder = PresentationBuilder(output_filename=output_file)
    builder.build_from_content(content)
    builder.save()
 
    print(f"\n✅ Presentation saved as: {output_file}")
 
 
if __name__ == '__main__':
    main()