from langchain_community.document_loaders import WebBaseLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()



load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')

prompt = PromptTemplate(
    template='Answer the following question - \n {question} from the following text - \n {text}',
    input_variables=['question', 'text']
)

parser = StrOutputParser()

url = 'https://en.wikipedia.org/wiki/Main_Page'

loader = WebBaseLoader(url)

docs = loader.load()

print(docs[0].page_content)

chain = prompt | model | parser

print(chain.invoke({'question': 'Can you brief about this page please', 'text':docs[0].page_content}))