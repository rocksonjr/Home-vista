from pymongo import MongoClient

client = MongoClient("mongodb+srv://rockson:ksF6OeL9xKNVJzCA@cluster0.hl0cw1w.mongodb.net/")
db = client["homevista_db"]

users_collection = db["users"]
properties_collection = db["properties"]

properties_collection.create_index("phone", unique=True)