# Pinecone RAG Studio

A small semantic-search application for university lecture notes. The project
loads curated study material into a Pinecone index and provides a Streamlit UI
for finding the most relevant passages with natural-language questions.

## Features

- Integrated Pinecone embeddings using `llama-text-embed-v2`
- Namespaced lecture-note records for isolated search
- Coverage of Data Analytics, Software Quality, and Computer Architecture
- Top-five semantic matches with module names and similarity scores
- Local secret management through environment variables

## Project structure

```text
.
|-- app.py             # Streamlit search interface
|-- ingest.py          # Pinecone index creation and note ingestion
|-- requirements.txt   # Reproducible Python dependencies
`-- .env.example       # Required environment variable template
```

## Getting started

1. Create and activate a virtual environment.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your Pinecone API key.
4. Create the index and upload the sample notes:

   ```bash
   python ingest.py
   ```

5. Start the search interface:

   ```bash
   streamlit run app.py
   ```

The ingestion script creates the `study-notes-search` index when it does not
already exist and writes records to the `university-notes` namespace. Pinecone
may need a few seconds before newly uploaded records appear in search results.

## Configuration

| Variable | Purpose |
| --- | --- |
| `PINECONE_API_KEY` | Authenticates index creation, ingestion, and search |

Never commit `.env`; it is intentionally ignored by Git.

## Current data set

The starter records cover classification, decision trees, association rules,
software testing, instruction pipelining, and control hazards. Add more records
to the `records` list in `ingest.py`, keeping each `_id` unique, then rerun the
script to update the namespace.
