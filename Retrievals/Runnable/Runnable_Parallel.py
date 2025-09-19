from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain.schema.runnable import RunnableSequence , RunnableParallel

load_dotenv()

model = ChatOpenAI()


prompt1 = PromptTemplate(
    template='Generate the tweet about topic {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate the linkdin post about topic {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'tweet' : RunnableSequence(prompt1,model,parser),
    'post' : RunnableSequence(prompt2,model,parser)
})

result = parallel_chain.invoke({'topic':'AI'});

print(result);


