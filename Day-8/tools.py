import chromadb
from langchain.tools import tool

HOURS = {
    # Keep your opening hours from Day 4
}

FAQS = {
    # Keep your 12 FAQ facts from Day 5
}

client = chromadb.PersistentClient(path="data/chroma")

faq = client.get_or_create_collection(
    name="sweet_crumbs_faq"
)

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)
