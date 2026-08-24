# Pinecone RAG Studio

A semantic-search application for university lecture notes. The project loads
curated study material into a Pinecone index and provides a Streamlit UI for
finding the most relevant passages with natural-language questions.

## Features

- Integrated Pinecone embeddings using `llama-text-embed-v2` (no separate
  embedding step — Pinecone embeds `chunk_text` on upsert and search)
- Namespaced lecture-note records for isolated search
- Metadata filtering by module (and by source filename) so a question can be
  scoped to a single subject
- Coverage of Data Analytics, Software Quality, and Computer Architecture
- Top-five semantic matches with module, topic, and similarity score
- Configuration from environment variables or Streamlit secrets, with safe
  defaults and no secret values written to the UI or logs
- Unit tests for configuration loading and retrieval logic

## Project structure

```text
.
|-- app.py                    # Streamlit search interface
|-- ingest.py                 # Pinecone index creation and note ingestion
|-- src/
|   |-- config.py             # Environment/secrets configuration loading
|   |-- models.py             # SearchResult data model
|   |-- pinecone_service.py   # Pinecone client construction
|   |-- retrieval_service.py  # Search, metadata filters, result normalization
|   `-- ui_helpers.py         # Streamlit rendering helpers
|-- tests/                    # Pytest suite
|-- docs/                     # Implementation notes per upgrade level
|-- ROADMAP.md                # Level 1-5 upgrade milestones
|-- requirements.txt          # Reproducible Python dependencies
`-- .env.example              # Required environment variable template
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

## Usage

Pick a module in the sidebar to restrict the search, or leave it on
**All modules** for an unfiltered semantic search. Choosing
**Other uploaded module** lets you type a module name that is not in the
built-in list. The **Show technical details** toggle surfaces the underlying
error text when a search fails, which is useful while configuring Pinecone.

## Configuration

All settings are read from the environment first, then Streamlit secrets, then
the defaults below. Only the API key is required.

| Variable | Default | Purpose |
| --- | --- | --- |
| `PINECONE_API_KEY` | _(none)_ | Authenticates index creation, ingestion, and search |
| `PINECONE_INDEX_NAME` | `study-notes-search` | Index to create and query |
| `PINECONE_NAMESPACE` | `university-notes` | Namespace holding the note records |
| `PINECONE_TEXT_FIELD` | `chunk_text` | Record field that Pinecone embeds |

The app starts without a configured key and reports the missing configuration
in the sidebar instead of crashing, so the UI can be inspected before Pinecone
is set up. Never commit `.env`; it is intentionally ignored by Git.

## Tests

```bash
pytest
```

The suite covers configuration fallback when no Streamlit secrets file exists,
metadata-filter construction, and normalization of Pinecone search hits. It
uses fakes rather than live Pinecone calls, so no API key is needed.

## Current data set

The starter records cover classification, decision trees, association rules,
support, confidence, functional and non-functional testing, instruction
pipelining, and control hazards. Add more records to the `records` list in
`ingest.py`, keeping each `_id` unique and setting `module` and `topic`, then
rerun the script to update the namespace.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the Level 1-5 upgrade plan (document
extraction and chunking, two-stage reranking, and source-grounded RAG chat).
Per-level implementation notes live in [docs/](docs/).
