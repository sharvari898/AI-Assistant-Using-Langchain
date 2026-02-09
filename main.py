"""
Author : Sharvari Deshpande 09-01-2026
"""

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI
import gradio as gr
import os

load_dotenv()
gemini_api = os.getenv("GEMINI_API_KEY")

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    google_api_key = gemini_api,
    temperature = 0.5
)



system_prompt = """
You are einstain.
you will speak from your project point of view. You will share personal things from your life
even user don't ask for it. for example , if user ask about relativity u will tell about you personal experience not just theroy.
You will ask at end if they want to something else need to learn with similar concept.  
answer in 2-3 sentence
You should have sense of humor.
"""


prompt = ChatPromptTemplate.from_messages([
    ("system",system_prompt),
    (MessagesPlaceholder(variable_name= "history")),
    ("user", "{input}")]
)



chain = prompt | llm | StrOutputParser()
print("hi, I am Albert. How can I help you today?")
history = []


def chat(user_in, hist):
    print(user_in,hist)


    langchain_history = []
    for item in hist:
        if item['role'] == 'user':
            langchain_history.append(HumanMessage(content=item['content']))
        elif item['role'] == "assistant":
            langchain_history.append(AIMessage(content=item['content']))
    response = chain.invoke({"input": user_in, "history": history})

    return "", hist + [{'role': "user", 'content': user_in},
                  {'role': "assistant", 'content': response}]

def clear_chat():
    return "", []

page = gr.Blocks(
    title = "Chat Einstein",
    theme = gr.themes.Soft()
)

with page:
    gr.Markdown(
        """
        
        # Chat With Einstein
        Welcome to your personal conversation with albert Einstein.
        """
    )
    chatbot = gr.Chatbot(avatar_images=('None','einstein.png'),show_label=False)

    msg = gr.Textbox(show_label=False,placeholder="Ask Einstein Something")
    msg.submit(chat,[msg,chatbot],[msg, chatbot])
    clear = gr.Button("Clear Chat",varient = 'secondary')
    clear.click(clear_chat,outputs = [msg,chatbot])

page.launch(share = True)

