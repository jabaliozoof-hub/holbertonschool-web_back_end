#!/usr/bin/env python3
"""List all documents in a Python collection."""


def list_all(mongo_collection):
    """Return a list of all documents in mongo_collection."""
    return list(mongo_collection.find())
