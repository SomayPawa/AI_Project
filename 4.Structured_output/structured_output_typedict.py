from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from typing import TypedDict,Annotated

load_dotenv();

model = ChatOpenAI(model="gpt-3.5-turbo")

class Review(TypedDict):
    summary : Annotated[str,"A brief summary of the review"]
    sentiment : Annotated[str,"Return sentiment of the review either negative , positive or neutral"]
    

structure_model = model.with_structured_output(Review);

result = structure_model.invoke("""I have been using this product for some time now and overall, I am quite satisfied. The quality and design are impressive, and it performs as expected. Its user-friendly, reliable, and worth the price.""")

print(result);