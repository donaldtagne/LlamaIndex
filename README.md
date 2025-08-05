# LlamaIndex RAG-System

Ein intelligentes Retrieval-Augmented Generation (RAG) System, das auf LlamaIndex basiert und eine benutzerfreundliche Streamlit-Webanwendung bietet.

## Was ist LlamaIndex?

**LlamaIndex** ist ein leistungsstarkes Framework für die Entwicklung von LLM-Anwendungen (Large Language Models). Es bietet eine umfassende Lösung für:

- **Dokumentenverarbeitung**: Automatische Extraktion und Strukturierung von Daten aus verschiedenen Quellen
- **Vektorindizierung**: Effiziente Speicherung und Abfrage von Dokumentenembeddings
- **RAG-Implementierung**: Nahtlose Integration von Retrieval und Generation
- **Query-Engine**: Intelligente Antwortgenerierung basierend auf relevanten Dokumenten

### Hauptfunktionen von LlamaIndex

1. **Dokumentenloader**: Unterstützt PDF, TXT, DOCX und viele weitere Formate
2. **Vektorindizierung**: Automatische Erstellung von Embeddings für schnelle Suche
3. **Query-Engine**: Intelligente Antwortgenerierung mit Quellenangaben
4. **Modulare Architektur**: Flexibel erweiterbar für verschiedene Anwendungsfälle

## Projektübersicht

Dieses Projekt implementiert ein vollständiges RAG-System mit folgenden Komponenten:

### Architektur

```
LLamaIndex/
├── app.py              # Streamlit-Hauptanwendung
├── rag_core.py         # LlamaIndex-Kernfunktionalität
├── requirements.txt    # Python-Abhängigkeiten
├── data/              # Dokumentenverzeichnis
└── README.md          # Diese Datei
```

### Technische Details

- **Frontend**: Streamlit für benutzerfreundliche Web-UI
- **Backend**: LlamaIndex für RAG-Funktionalität
- **Dokumentenverarbeitung**: Automatische Indizierung und Embedding-Erstellung
- **Chat-Interface**: Interaktive Konversation mit Dokumenten

## Installation

### Voraussetzungen

- Python 3.8 oder höher
- pip (Python Package Manager)

### Schritt-für-Schritt Installation

1. **Repository klonen oder herunterladen**
   ```bash
   git clone <repository-url>
   cd LLamaIndex
   ```

2. **Virtuelle Umgebung erstellen**
   ```bash
   python -m venv venv
   ```

3. **Virtuelle Umgebung aktivieren**
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```

4. **Abhängigkeiten installieren**
   ```bash
   pip install -r requirements.txt
   ```

5. **Umgebungsvariablen konfigurieren**
   
   Erstellen Sie eine `.env` Datei im Hauptverzeichnis:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## Verwendung

### Anwendung starten

```bash
streamlit run app.py
```

Die Anwendung wird unter `http://localhost:8501` verfügbar sein.

### Workflow

1. **Dokument hochladen**: Wählen Sie eine PDF-, TXT- oder DOCX-Datei aus
2. **Automatische Verarbeitung**: Das System erstellt automatisch einen Vektorindex
3. **Fragen stellen**: Stellen Sie Fragen zu Ihrem Dokument
4. **Intelligente Antworten**: Erhalten Sie präzise Antworten mit Quellenangaben

### Features

- **Multi-Format Support**: PDF, TXT, DOCX
- **Chat-Historie**: Speicherung vergangener Konversationen
- **Quellenangaben**: Transparente Darstellung verwendeter Dokumentenabschnitte
- **Responsive Design**: Optimiert für verschiedene Bildschirmgrößen
- **Neuer Chat**: Möglichkeit, neue Konversationen zu starten

## Code-Erklärung

### app.py - Hauptanwendung

```python
# Session State Management
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Dokumentenverarbeitung
if uploaded_file is not None:
    # Automatische Indizierung
    index = get_rag_index(DATA_DIR)
    query_engine = index.as_query_engine()
```

### rag_core.py - LlamaIndex Integration

```python
def get_rag_index(data_path: str):
    @st.cache_resource
    def load_and_index_documents():
        documents = SimpleDirectoryReader(input_dir=data_path).load_data()
        index = VectorStoreIndex.from_documents(documents)
        return index
```

## Benutzeroberfläche

### Hauptfunktionen

1. **Dokumenten-Upload**: Drag & Drop oder Dateiauswahl
2. **Chat-Interface**: Interaktive Konversation
3. **Seitenleiste**: Chat-Historie und Navigation
4. **Quellenanzeige**: Transparente Darstellung der Informationsquellen

### Benutzerfreundlichkeit

- Intuitive Bedienung
- Echtzeit-Feedback
- Responsive Design
- Klare Fehlermeldungen

## Konfiguration

### Umgebungsvariablen

| Variable | Beschreibung | Beispiel |
|----------|--------------|----------|
| `OPENAI_API_KEY` | OpenAI API-Schlüssel | `sk-...` |

### Anpassbare Parameter

- **Chunk-Größe**: Dokumentenaufteilung für bessere Verarbeitung
- **Embedding-Modell**: Verschiedene Modelle für unterschiedliche Anwendungen
- **Query-Parameter**: Anpassung der Antwortgenerierung

## Erweiterte Funktionen

### Geplante Erweiterungen

- [ ] **Multi-Dokument Support**: Mehrere Dokumente gleichzeitig
- [ ] **Export-Funktionen**: Speichern von Konversationen
- [ ] **Erweiterte Filter**: Spezifische Dokumentenbereiche
- [ ] **API-Integration**: REST-API für externe Anwendungen

### Anpassungsmöglichkeiten

1. **Eigene Dokumentenloader**: Unterstützung für spezielle Formate
2. **Custom Embeddings**: Integration eigener Embedding-Modelle
3. **Erweiterte Query-Engine**: Anpassung der Antwortgenerierung

## Troubleshooting

### Häufige Probleme

1. **API-Schlüssel nicht gefunden**
   ```
   Lösung: Überprüfen Sie die .env Datei
   ```

2. **Dokument wird nicht verarbeitet**
   ```
   Lösung: Überprüfen Sie das Dateiformat
   ```

3. **Langsame Antworten**
   ```
   Lösung: Reduzieren Sie die Dokumentengröße
   ```

### Debug-Modus

```bash
streamlit run app.py --logger.level debug
```

## Weitere Ressourcen

### LlamaIndex Dokumentation

- [Offizielle Dokumentation](https://docs.llamaindex.ai/)
- [GitHub Repository](https://github.com/run-llama/llama_index)
- [Community Forum](https://community.llamaindex.ai/)

### Tutorials und Beispiele

- [Getting Started Guide](https://docs.llamaindex.ai/en/stable/getting_started/index.html)
- [RAG Tutorial](https://docs.llamaindex.ai/en/stable/examples/retrieval/retrieval_guide.html)
- [Custom Loaders](https://docs.llamaindex.ai/en/stable/examples/data_connectors/custom_data_loaders.html)

## Beitragen

### Entwicklungsumgebung einrichten

1. Fork des Repositories
2. Feature-Branch erstellen
3. Änderungen implementieren
4. Tests hinzufügen
5. Pull Request erstellen

### Coding Standards

- PEP 8 für Python-Code
- Docstrings für alle Funktionen
- Type Hints wo möglich
- Unit Tests für neue Features

## Lizenz

Dieses Projekt steht unter der MIT-Lizenz. Siehe [LICENSE](LICENSE) für Details.

## Danksagungen

- **LlamaIndex Team** für das großartige Framework
- **Streamlit Team** für die benutzerfreundliche Web-Framework
- **OpenAI** für die LLM-API

## Support

Bei Fragen oder Problemen:

1. Überprüfen Sie die [Dokumentation](https://docs.llamaindex.ai/)
2. Suchen Sie in den [Issues](https://github.com/run-llama/llama_index/issues)
3. Erstellen Sie ein neues Issue mit detaillierter Beschreibung

---

**Entwickelt mit LlamaIndex** 