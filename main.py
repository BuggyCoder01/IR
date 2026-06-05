import ir_datasets
import os

# Check Clinical Trials dataset
print("Loading Clinical Trials (trec-pm-2018)...")
ct = ir_datasets.load("clinicaltrials/2017/trec-pm-2018")
print(f"Documents count: {ct.docs_count()}")
print(f"Queries count: {ct.queries_count()}")
print(f"Qrels count: {ct.qrels_count()}")

# Show a sample document
for doc in ct.docs_iter():
    print(f"Sample doc: {doc.doc_id} - {doc.title[:100]}")
    break

# Check ANTIQUE dataset (using the training split)
print("\nLoading ANTIQUE (split200-train)...")
antique = ir_datasets.load("antique/train/split200-train")
print(f"Documents count: {antique.docs_count()}")
print(f"Queries count: {antique.queries_count()}")
print(f"Qrels count: {antique.qrels_count()}")

# Show a sample
for doc in antique.docs_iter():
    print(f"Sample doc: {doc.doc_id} - {doc.text[:100]}")
    break