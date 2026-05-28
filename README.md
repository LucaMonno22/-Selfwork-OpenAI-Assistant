# TechFix Support Assistant

Questo progetto è un assistente virtuale basato su **OpenAI Assistant API**, progettato per fornire supporto tecnico ai clienti di "TechFix". Il sistema integra funzionalità di **RAG (Retrieval-Augmented Generation)** per consultare la knowledge base aziendale ed è in grado di automatizzare l'invio di email di benvenuto tramite l'integrazione con **Resend**.

## 🛠 Architettura del Sistema
Il sistema si compone di tre pilastri fondamentali:
* **Frontend:** Gestito da **Chainlit** per un'interfaccia chat reattiva.
* **Logica di Backend:** La classe `ChatLogic` gestisce il ciclo di vita dei thread, l'interrogazione dell'assistente e l'esecuzione delle funzioni (`Tool Calls`).
* **Intelligenza Artificiale:** L'assistente OpenAI utilizza un **Vector Store** per reperire informazioni tecniche in tempo reale dai documenti aziendali (`Info.txt` e `more_info.txt`).

## 🚀 Caratteristiche Principali
* **Knowledge Base Dinamica:** Risponde a domande su servizi di riparazione, configurazione reti e consulenza basandosi sui file caricati.
* **Automazione Email:** Riconosce i dati del cliente (Nome ed Email) nel testo e invia automaticamente un'email di benvenuto tramite l'API di Resend.
* **Ciclo di conversazione persistente:** Gestione dei `Thread` per mantenere il contesto della chat.