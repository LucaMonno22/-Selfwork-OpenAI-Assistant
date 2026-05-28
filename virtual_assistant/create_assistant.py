import os
from dotenv import load_dotenv
from openai import OpenAI

# Carichiamo le variabili d'ambiente
load_dotenv()

def create_new_assistant():
    api_key = os.getenv("OPENAI_KEY")
    client = OpenAI(api_key=api_key)

    TOOLS = [
        {
            "type": "function",
            "function": {
                "name": "send_email",
                "description": "Invia un'email di benvenuto quando il cliente fornisce nome ed email",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string", "description": "nome del cliente"},
                        "email": {"type": "string", "description": "email del cliente"},
                    },
                    "required": ["name", "email"],
                },
            },
        },
        {"type": "file_search"},
    ]

    print("Creazione assistente in corso...")
    assistant = client.beta.assistants.create(
        name="TechFix Support Assistant",
        instructions="""
        Sei l'assistente ufficiale di TechFix.
        Aiuti i clienti con informazioni sui servizi di riparazione, configurazione reti e consulenza.
        Se un cliente condivide il proprio NOME e INDIRIZZO EMAIL, usa la funzione 'send_email'.
        NON INVIARE EMAIL SENZA AVERE ENTRAMBI I DATI.
        """,
        tools=TOOLS,
        model="gpt-4o-mini",
    )

    print(f"Creazione Vector Store...")
    vector_store = client.beta.vector_stores.create(name="Knowledge Base TechFix")

    file_paths = ["./kb/Info.txt", "./kb/more_info.txt"]
    
    print("Caricamento file nel Vector Store...")
    file_streams = [open(path, "rb") for path in file_paths]
    file_batch = client.beta.vector_stores.file_batches.upload_and_poll(
        vector_store_id=vector_store.id, files=file_streams
    )

    print("Aggiornamento assistente con le risorse...")
    assistant = client.beta.assistants.update(
        assistant_id=assistant.id,
        tool_resources={"file_search": {"vector_store_ids": [vector_store.id]}},
    )

    return assistant

if __name__ == "__main__":
    # Avvio del processo
    try:
        assistant = create_new_assistant()
        print(f"\n\nSUCCESS! Assistant ID: {assistant.id}\n\n")
    except Exception as e:
        print(f"\n\nERRORE DURANTE LA CREAZIONE: {e}\n\n")