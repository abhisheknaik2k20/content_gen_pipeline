from google import genai
from dotenv import load_dotenv
import os


class MakeAPIRequest:
    def __init__(self):
        load_dotenv()
        try :
            self.client = genai.Client(api_key=os.environ.get('GEMINI_API_KEY'))
        except ValueError as error :
            print(error)
        
    def make_api_call(self, req = ''):
        try:
            response =self.client.models.generate_content(model='gemini-2.5-flash', contents= req)
            return response
        except Exception as error :
            print(error)
        
if __name__ == '__main__':
    mar = MakeAPIRequest()
    response =  mar.make_api_call(req=input("Enter Your Request : "))
    print(response.text)
