from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

def ask_gemini(questions):
    model = ChatGoogleGenerativeAI(model = "gemma-4-26b-a4b-it", temperature = 0)
    result = model.invoke(questions)
    return result.text

if __name__ == "__main__":
    print(ask_gemini("Write 5 line poem about Cricket"))
