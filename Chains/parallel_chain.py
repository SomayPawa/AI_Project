from langchain_openai import ChatOpenAI;
from dotenv import load_dotenv;
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser;
from langchain.schema.runnable import RunnableParallel


load_dotenv();

model1 = ChatOpenAI(model="gpt-3.5-turbo")
model2 = ChatOpenAI(model="gpt-4o")

prompt1 = PromptTemplate(
    template='Generate short and simple note from the following text \n {text}',
    input_variables=['text']
)

prompt2 = PromptTemplate(
    template='Generate 2 question answer from the following text \n {text}',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template='Merge the provided notes and quiz into a single document \n notes -> {notes} and quiz -> {quiz}',
    input_variables=['notes','quiz']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'notes': prompt1 | model1 | parser,
    'quiz': prompt2 | model2 | parser
})

merge_chain = prompt3 | model1 | parser

chain = parallel_chain | merge_chain

text = """
Scikit-learn, often written as sklearn, is one of the most widely used machine learning libraries in Python. It provides simple and efficient tools for data mining, data analysis, and machine learning. The library is built on top of core scientific libraries like NumPy, SciPy, and Matplotlib, making it a powerful and flexible tool for researchers, data scientists, and developers.

The primary philosophy of Scikit-learn is to make machine learning accessible and efficient for both beginners and professionals. Its API is designed to be consistent, intuitive, and user-friendly, so you can quickly build, train, evaluate, and deploy models with just a few lines of code.
"""

result = chain.invoke({'text' : text});
print(result);


