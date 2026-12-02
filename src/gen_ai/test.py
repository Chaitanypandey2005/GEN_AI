from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm=ChatGroq(
    model_name='openai/gpt-oss-120b',
    temperature=0.6
 )

user=input("Ask your Query:")

response=llm.invoke(user)


print(response.content)











