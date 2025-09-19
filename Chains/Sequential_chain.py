from langchain_openai import ChatOpenAI;
from dotenv import load_dotenv;
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser;

load_dotenv();
model = ChatOpenAI()

prompt1 = PromptTemplate(
    template='Generate the detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a 2 pointer summary from the following text\n {text}',
    input_variables=['text']
)


parser = StrOutputParser()

chains = prompt1 | model | parser | prompt2 | model | parser

result = chains.invoke({'topic':'unemployment in india'})

print(result)

