#!/usr/bin/env python3
"""Insert a new document in a collection based on kwargs."""


def insert_school(mongo_collection, **kwargs):
    """Insert kwargs as a document and return the new _id."""
    result = mongo_collection.insert_one(kwargs)
    return result.inserted_id
