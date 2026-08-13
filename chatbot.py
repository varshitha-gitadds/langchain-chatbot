# from dotenv import load_dotenv
# from langchain_google_genai import ChatGoogleGenerativeAI

# # Load API key from .env
# load_dotenv()

# # Create Gemini model
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.6-flash"
# )

# # Ask a question
# response = llm.invoke("Hey ,Who is prime minister of India")

# print(response.text)#if response.content added then gives metadata along with reponse



# from dotenv import load_dotenv

# from langchain_google_genai import ChatGoogleGenerativeAI
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser


# # Load API key from .env
# load_dotenv()


# # Create Gemini model
# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.6-flash"
# )


# # Create prompt template
# prompt = ChatPromptTemplate.from_messages([
#     (
#         "system",
#         "You are a helpful and knowledgeable AI assistant. "
#         "Give clear, accurate and beginner-friendly answers."
#     ),
#     (
#         "human",
#         "{question}"
#     )
# ])


# # Convert model output into a simple string
# parser = StrOutputParser()


# # Create the chain
# chain = prompt | llm | parser


# # Chatbot loop
# print("🤖 Chatbot started! Type 'exit' to quit.\n")

# while True:
#     question = input("You: ")

#     if question.lower() == "exit":
#         print("Chatbot: Goodbye! 👋")
#         break

#     try:
#         response = chain.invoke({
#             "question": question
#         })

#         print("Bot:", response)
#         print()

#     except Exception as e:
#         print("Error:", e)



from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# Load API key from .env
load_dotenv()


# Create Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash"
)


# Create prompt template
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful and knowledgeable AI assistant. "
        "Give clear, accurate and beginner-friendly answers."
    ),
    (
        "human",
        "{question}"
    )
])


# Convert model output into a simple string
parser = StrOutputParser()


# Create the LangChain chain
chain = prompt | llm | parser