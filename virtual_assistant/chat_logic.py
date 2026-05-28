from dataclasses import dataclass
from typing import Optional
import json
import resend
from openai import OpenAI

class ChatLogic:
    def __init__(self, openai_key: str, resend_key: str, assistant_id: str):
        self.client = OpenAI(api_key=openai_key)
        resend.api_key = resend_key
        self.assistant_id = assistant_id
        self.thread_id = None

    def initialize_thread(self):
        if not self.thread_id:
            thread = self.client.beta.threads.create()
            self.thread_id = thread.id
        return self.thread_id

    def send_email(self, name: str, email: str) -> str:
        try:
            resend.Emails.send({
                "from": "onboarding@resend.dev",
                "to": email,
                "subject": "Benvenuto in TechFix",
                "html": f"<p>Ciao {name}, grazie per aver scelto TechFix per la tua assistenza informatica.</p>"
            })
            return "Email sent successfully"
        except Exception as e:
            return f"Failed to send email: {str(e)}"

    def handle_function_calls(self, run, thread_id: str):
        tool_calls = run.required_action.submit_tool_outputs.tool_calls
        tool_outputs = []
        for tool in tool_calls:
            function_name = tool.function.name
            function_args = json.loads(tool.function.arguments)
            if function_name == "send_email":
                output = self.send_email(**function_args)
            tool_outputs.append({"tool_call_id": tool.id, "output": output})
        return self.client.beta.threads.runs.submit_tool_outputs_and_poll(
            thread_id=thread_id, run_id=run.id, tool_outputs=tool_outputs
        )

    def process_message(self, user_message: str) -> Optional[str]:
        thread_id = self.initialize_thread()
        self.client.beta.threads.messages.create(thread_id=thread_id, role="user", content=user_message)
        
        # Avvia l'esecuzione
        run = self.client.beta.threads.runs.create_and_poll(thread_id=thread_id, assistant_id=self.assistant_id)
        
        # Ciclo di controllo: finché lo stato non è "completed"
        while run.status != "completed":
            if run.status == "requires_action":
                run = self.handle_function_calls(run, thread_id)
            else:
                # Se è in stato di attesa o elaborazione, recupera lo stato aggiornato
                run = self.client.beta.threads.runs.retrieve(thread_id=thread_id, run_id=run.id)
            
            # Aggiungi una piccola pausa se necessario o gestisci errori
            if run.status == "failed":
                return "Mi dispiace, si è verificato un errore durante l'elaborazione."

        # Recupera i messaggi
        messages = self.client.beta.threads.messages.list(thread_id=thread_id)
        # Assicurati di prendere l'ultimo messaggio dell'assistente
        for message in messages.data:
            if message.role == "assistant":
                return message.content[0].text.value
        return None