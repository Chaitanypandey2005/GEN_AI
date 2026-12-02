from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatpromptTemplate


load_dotenv()
llm = ChatGroq(
    model = "gpt-4os-8k",
    temperature=0.7
    model="gpt-40",
    temperature=0

)

prompt=ChatPromptTemplate.from_messages([
    ("system", """You are an information extraction assistant. Given a paragraph, extract the key 
     information — names, dates, locations, organizations, numbers, and important facts — 
     and present it as clear, human-readable plain text. 
     Do NOT output JSON, a dictionary, or a code block.  use bullet points or 
     key-value pairs. Write it as short, well-organized sentences, as if you were 
     summarizing the paragraph's key facts to a colleague."""),
])("human", "Extract the important information from this paragraph and give me a short summary:\n\n{paragraph}")

para=input("Enter your paragraph to extract information")
final_prompt=prompt.invoke({"paragraph": para})
response=model.invoke(final_prompt)
print(response.content)