from bites_ai.utils.firestore_client import get_firestore_client



def delete_test_docs(db, collection='news_items'):
    docs = db.collection(collection).stream()
    for doc in docs:
        if doc.id.startswith("test_"):
            print(f"Deleting {doc.id}")
            doc.reference.delete()

db = get_firestore_client("bites-ai-firebase.json")
delete_test_docs(db)