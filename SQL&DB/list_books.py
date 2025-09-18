import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def list_books():
    resp = sb.table("books").select("*").order("book_id").execute()
    return resp.data

if __name__ == "__main__":
    books = list_books()
    print("Books Available:")
    for b in books:
        print(f"ID: {b['book_id']}, Title: {b['title']}, Author: {b['author']}, Category: {b['category']}, Stock: {b['stock']}")
