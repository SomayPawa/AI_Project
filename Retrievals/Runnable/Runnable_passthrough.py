from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableSequence , RunnableParallel,RunnablePassthrough

load_dotenv()
model = ChatOpenAI()

prompt1= PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='EXplain the text {text}',
    input_variables=['text']
)

parser = StrOutputParser()

chain1 = RunnableSequence(prompt1,model,parser)

chain2 = RunnableParallel({
    'joke' : RunnablePassthrough(),
    'Explain' : RunnableSequence(prompt2,model,parser)
});

chain = RunnableSequence(chain1,chain2);

print(chain.invoke({'topic':'AI'}));