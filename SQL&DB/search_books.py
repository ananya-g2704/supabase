import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def search_books(keyword):
    kw = f"%{keyword}%"
    resp = sb.table("books").select("*").ilike("title", kw).execute()
    resp2 = sb.table("books").select("*").ilike("author", kw).execute()
    resp3 = sb.table("books").select("*").ilike("category", kw).execute()
    # Combine results and remove duplicates by book_id
    all_books = {b['book_id']: b for b in (resp.data + resp2.data + resp3.data)}
    return list(all_books.values())

if __name__ == "__main__":
    keyword = input("Enter keyword to search (title/author/category): ").strip()
    books = search_books(keyword)
    if not books:
        print("No books found.")
    else:
        print("Search Results:")
        for b in books:
            print(f"ID: {b['book_id']}, Title: {b['title']}, Author: {b['author']}, Category: {b['category']}, Stock: {b['stock']}")
