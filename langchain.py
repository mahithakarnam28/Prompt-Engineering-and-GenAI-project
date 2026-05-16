from langchain_classic.chains import LLMChain
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.prompts import PromptTemplate
prompt = PromptTemplate(
    input_variables=['topic'],
    template = """act as a good teacher and generate best answer for {topic} in 2 lines with 8-10 words each line """
)
llm = ChatGoogleGenerativeAI(
    model = 'gemini-2.5-flash-lite',
    google_api_key= 'AIzaSyATwL-iL-AmJDn9M6HG0Te1FEL5uzocWkY'
)
chain = LLMChain(
llm=llm,
prompt=prompt
)

result = chain.run('Artificial intelligence')
print(result)