#!/usr/bin/env python3
"""Update all topics of a school document based on name."""


def update_topics(mongo_collection, name, topics):
    """Set topics for all documents matching name."""
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
