import os
import chainlit as cl
from dotenv import load_dotenv
from chat_logic import ChatLogic

# Caricamento variabili d'ambiente
load_dotenv()

OPENAI_KEY = os.getenv('OPENAI_KEY')
RESEND_KEY = os.getenv('RESEND_KEY')
ASSISTANT_ID = os.getenv('ASSISTANT_ID')

@cl.on_chat_start
def on_chat_start():
    """Inizializza una nuova sessione di chat."""
    cl.user_session.set("chat_logic", ChatLogic(
        openai_key=OPENAI_KEY,
        resend_key=RESEND_KEY,
        assistant_id=ASSISTANT_ID
    ))

@cl.on_message
async def main(message: cl.Message):
    """Gestisce ogni nuovo messaggio ricevuto nella chat."""
    user_message = message.content

    chat_logic = cl.user_session.get("chat_logic")
    response = chat_logic.process_message(user_message)

    await cl.Message(
        author="assistant",
        content=response
    ).send()