import os
import time

from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")

if not api_key:
    raise ValueError("PINECONE_API_KEY was not found in the .env file.")

pc = Pinecone(api_key=api_key)

INDEX_NAME = "study-notes-search"
NAMESPACE = "university-notes"

# Create an index that automatically generates embeddings from chunk_text.
if not pc.has_index(INDEX_NAME):
    print("Creating Pinecone index...")

    pc.create_index_for_model(
        name=INDEX_NAME,
        cloud="aws",
        region="us-east-1",
        embed={
            "model": "llama-text-embed-v2",
            "field_map": {
                "text": "chunk_text"
            }
        }
    )

    print("Index created.")
    time.sleep(10)

index = pc.Index(INDEX_NAME)

records = [
    {
        "_id": "classification-1",
        "chunk_text": (
            "Classification is a supervised machine-learning technique. "
            "It learns from labelled training data and predicts a category "
            "or class for new observations."
        ),
        "module": "Data Analytics",
        "topic": "Classification"
    },
    {
        "_id": "decision-tree-1",
        "chunk_text": (
            "A decision tree classifies data using a tree-like structure. "
            "Internal nodes represent tests, branches represent outcomes, "
            "and leaf nodes represent predicted classes."
        ),
        "module": "Data Analytics",
        "topic": "Decision Trees"
    },
    {
        "_id": "association-rule-1",
        "chunk_text": (
            "Association-rule mining discovers relationships between items "
            "that frequently occur together in a dataset. It is commonly used "
            "for market-basket analysis."
        ),
        "module": "Data Analytics",
        "topic": "Association Rules"
    },
    {
        "_id": "support-1",
        "chunk_text": (
            "Support measures how frequently an itemset appears in all "
            "transactions. Higher support means the itemset occurs more often."
        ),
        "module": "Data Analytics",
        "topic": "Support"
    },
    {
        "_id": "confidence-1",
        "chunk_text": (
            "Confidence measures how often the consequent appears in "
            "transactions that contain the antecedent of an association rule."
        ),
        "module": "Data Analytics",
        "topic": "Confidence"
    },
    {
        "_id": "functional-testing-1",
        "chunk_text": (
            "Functional testing verifies whether software functions operate "
            "according to their specified requirements. It focuses on what "
            "the system does."
        ),
        "module": "Software Quality",
        "topic": "Functional Testing"
    },
    {
        "_id": "nonfunctional-testing-1",
        "chunk_text": (
            "Non-functional testing evaluates characteristics such as "
            "performance, security, usability, reliability and scalability."
        ),
        "module": "Software Quality",
        "topic": "Non-functional Testing"
    },
    {
        "_id": "pipeline-1",
        "chunk_text": (
            "Instruction pipelining divides instruction execution into stages. "
            "Different instructions can be processed in different stages at "
            "the same time, improving processor throughput."
        ),
        "module": "Computer Architecture",
        "topic": "Pipelining"
    },
    {
        "_id": "control-hazard-1",
        "chunk_text": (
            "A control hazard occurs when a branch instruction makes the next "
            "instruction address uncertain. Incorrectly fetched instructions "
            "may need to be flushed from the pipeline."
        ),
        "module": "Computer Architecture",
        "topic": "Control Hazards"
    }
]

print("Uploading notes...")

index.upsert_records(
    namespace=NAMESPACE,
    records=records
)

print(f"Successfully uploaded {len(records)} lecture-note sections.")
print("The records may take a few seconds to become searchable.")