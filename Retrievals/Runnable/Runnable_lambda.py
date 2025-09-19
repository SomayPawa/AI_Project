from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableSequence , RunnableParallel,RunnableLambda,RunnablePassthrough



load_dotenv()
model = ChatOpenAI()


def word_count(text):
    return len(text.split());

prompt1= PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

chain1 = RunnableSequence(prompt1,model,parser)

chain2 = RunnableParallel({
    'joke' : RunnablePassthrough(),
    'Word count' : RunnableLambda(word_count) 
});

chain = RunnableSequence(chain1,chain2);

print(chain.invoke({'topic':'cricket'}));