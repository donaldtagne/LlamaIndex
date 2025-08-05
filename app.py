# app.py 

import streamlit as st
import os
import shutil
from rag_core import get_rag_index
from dotenv import load_dotenv

# --- Setup und Konfiguration ---
st.set_page_config(page_title="Streamlit RAG mit LlamaIndex", layout="wide")

# Lade Umgebungsvariablen
load_dotenv()

# --- Initialisierung des Session States ---
# Initialisiere die Chat-Historie als eine Liste von Dictionaries
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Initialisiere die Query Engine und den Dateistatus
if "query_engine" not in st.session_state:
    st.session_state["query_engine"] = None

if "file_processed" not in st.session_state:
    st.session_state["file_processed"] = False

# --- Seitenleiste für die Chat-Historie ---
# --- Seitenleiste für die Chat-Historie ---
with st.sidebar:
    st.title("Chat-Historie")
    
    if st.button("➕ Neuer Chat"):
        st.session_state["messages"] = []
        st.session_state["query_engine"] = None
        st.session_state["file_processed"] = False
        st.rerun()

    # Zeige die vergangenen Konversationen nur an, wenn es welche gibt
    if st.session_state["messages"]:
        st.markdown("---")
        st.markdown("**Vergangene Chats:**")
        # Zeige alle Nachrichten des Benutzers in der Sidebar an
        for msg in st.session_state["messages"]:
            if msg["role"] == "user":
                # Klicke auf die Nachricht, um sie im Hauptfenster anzuzeigen
                if st.button(f"💬 {msg['content'][:30]}..."):
                    # Logik zum Laden einer Konversation
                    st.session_state["active_chat"] = msg
                    st.rerun()
    else:
        st.info("Noch keine Konversation vorhanden.")

# --- Hauptbereich der Anwendung ---
st.title("📄 Streamlit RAG-System")
st.markdown("Laden Sie ein Dokument hoch und stellen Sie Fragen zu dessen Inhalt.")

DATA_DIR = "data"
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Uploader für Dokumente
uploaded_file = st.file_uploader("Wählen Sie eine Datei aus", type=["txt", "pdf", "docx"])

if uploaded_file is not None and not st.session_state["file_processed"]:
    with st.spinner("Dokument wird verarbeitet und indiziert..."):
        # Lösche alte Daten, um eine saubere Neu-Indizierung zu gewährleisten
        for filename in os.listdir(DATA_DIR):
            file_path = os.path.join(DATA_DIR, filename)
            try:
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)
                elif os.path.isdir(file_path):
                    shutil.rmtree(file_path)
            except Exception as e:
                st.error(f"Fehler beim Löschen alter Dateien: {e}")
        
        # Speichere die neue Datei
        file_path = os.path.join(DATA_DIR, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        st.success(f"Datei '{uploaded_file.name}' erfolgreich hochgeladen.")

    # Index-Erstellung
    index = get_rag_index(DATA_DIR)
    st.session_state["query_engine"] = index.as_query_engine()
    st.session_state["file_processed"] = True
    st.rerun() # Seite neu laden, um den Chat zu aktivieren

# --- Chat-Interface ---
if st.session_state["file_processed"]:
    st.subheader("Stellen Sie Ihre Frage:")

    # Zeige die gesamte Chat-Historie im Hauptfenster an
    for msg in st.session_state["messages"]:
        st.chat_message(msg["role"]).write(msg["content"])
    
    # Benutzereingabe
    user_query = st.chat_input("Ihre Frage an das Dokument...")
    
    if user_query:
        # Füge die Frage des Benutzers zur Historie hinzu
        st.session_state["messages"].append({"role": "user", "content": user_query})
        st.chat_message("user").write(user_query)

        with st.spinner("Antwort wird generiert..."):
            query_engine = st.session_state["query_engine"]
            response = query_engine.query(user_query)

            # Füge die Antwort des Assistenten zur Historie hinzu
            st.session_state["messages"].append({"role": "assistant", "content": response.response})
            st.chat_message("assistant").write(response.response)

            # Zeige die Quellen an (optional)
            if response.source_nodes:
                with st.expander("Verwendete Quellen anzeigen"):
                    for node in response.source_nodes:
                        st.info(f"**Score:** {node.score:.2f}")
                        st.text(node.text)

else:
    st.info("Bitte laden Sie zuerst ein Dokument hoch, um das RAG-System zu starten.")