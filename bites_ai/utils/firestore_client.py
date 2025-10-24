"""
firestore_client.py

Provides a utility function to initialize and return a Firestore client
using a service account JSON key. Centralizes Firestore authentication logic
so other modules can easily import and use the same connection setup.

Usage:
    from utils.firestore_client import get_firestore_client
    db = get_firestore_client('path/to/serviceAccountKey.json')
"""


import firebase_admin
from firebase_admin import credentials, firestore

def get_firestore_client(service_account_file):
    """
    Initialize a Firestore client using the given service account JSON file.
    
    Args:
        service_account_files (str): Path to the Firebase service account JSON key.
        
    Returns:
        firestore.client: An authenticated Firestore client instance.
    
    Raises:
        firebase_admin.exception.FirebaseError: If initialization fails.
    """
    cred = credentials.Certificate(service_account_file)
    firebase_admin.initialize_app(cred)
    return firestore.client()
