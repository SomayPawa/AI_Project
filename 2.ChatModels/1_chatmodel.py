# from langchain_openai import ChatOpenAI
# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv

# load_dotenv()

# google_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# # openai_model = ChatOpenAI(model='gpt-4', temperature=0.7, max_completion_tokens=10)

# prompt = "What is the capital of India?"

# google_result = google_model.invoke(prompt)
# # openai_result = openai_model.invoke(prompt)

# print("Google Gemini result:", google_result)

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()  

google_model = ChatGoogleGenerativeAI(model="gemini-1.5-flash") 

prompt = "What is the capital of India?"
google_result = google_model.invoke(prompt)

print("Google Gemini result:", google_result)
