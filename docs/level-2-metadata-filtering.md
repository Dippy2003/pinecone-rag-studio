# Level 2: Metadata filtering

## What was implemented

- A reusable `build_metadata_filter` function for module and filename filters.
- A module selector that keeps "All modules" unfiltered and accepts custom
  uploaded module names.
- A retrieval service that sends filters to Pinecone separately from the text
  query and normalizes results into a typed model.
- Result cards that show module, topic, filename, page, and score when present.
- Friendly validation and optional technical error details.
- Unit tests covering required filter behavior and search forwarding.

## What to learn

Metadata is structured information attached to a record, such as its module or
filename. Semantic similarity compares the meaning of the question with the
meaning of `chunk_text`. A metadata filter is different: it first limits which
records are eligible, so a Computer Architecture search cannot return a Data
Analytics record even if the words look similar.

A namespace separates a whole group of records. A metadata filter selects a
subset inside that namespace. Metadata does not automatically affect semantic
similarity because Pinecone generates the embedding from the configured text
field, which is `chunk_text` in this project.

## Important code

- `src/retrieval_service.py`: filter construction and semantic search.
- `src/models.py`: predictable normalized search results.
- `app.py`: module selection and the beginner-friendly search workflow.

## Commands

```powershell
python -m pytest -q
python -m compileall app.py src
streamlit run app.py
```

## What the interface should show

Choose a module in the sidebar, enter a natural-language question, and select
**Search notes**. The page should show up to five result cards. Each card shows
the note text, module, score, and any available source metadata.

## Manual tests

1. Search `What is classification?` using All modules and Data Analytics.
2. Repeat it with Software Quality and confirm Data Analytics notes are absent.
3. Search `How can several processor instructions be handled at the same time?`
   under Computer Architecture and confirm that pipelining is retrieved.
4. Submit a blank question and confirm that a friendly warning appears.

## Common errors

- **Missing key:** add `PINECONE_API_KEY` to `.env`, never to source code.
- **No matching notes:** confirm the selected module exactly matches record
  metadata and wait briefly after ingestion.
- **Index error:** confirm `PINECONE_INDEX_NAME` and the configured Pinecone
  project contain the integrated-embedding index.

## Check your understanding

1. Why does "All modules" omit the filter instead of sending an empty filter?
2. How is a namespace different from a module metadata filter?
3. Why is the module value passed as data rather than inserted into a query
   string?

Git commit: `feat: add module metadata filtering`
