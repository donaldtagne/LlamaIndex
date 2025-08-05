# rag_core.py

import os
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
import streamlit as st

def get_rag_index(data_path: str):
    """
    Lade Dokumente und erstelle einen Vektor-Index.
    Die Funktion wird gecacht, um die Indexierung nur einmal durchzuführen.
    """
    @st.cache_resource
    def load_and_index_documents():
        print(f"Lade und indiziere Dokumente aus: {data_path}")
        documents = SimpleDirectoryReader(input_dir=data_path).load_data()
        index = VectorStoreIndex.from_documents(documents)
        return index

    return load_and_index_documents()