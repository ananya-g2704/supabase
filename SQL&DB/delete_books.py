import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def delete_book(book_id: int):
    # Check if book is currently borrowed
    borrowed = sb.table("borrow_records") \
                 .select("record_id") \
                 .eq("book_id", book_id) \
                 .is_("return_date", None) \
                 .execute()
    
    if borrowed.data:
        return {"error": "Book is currently borrowed. Cannot delete."}
    
    resp = sb.table("books").delete().eq("book_id", book_id).execute()
    return resp.data

if __name__ == "__main__":
    book_id = int(input("Enter Book ID to delete: ").strip())
    result = delete_book(book_id)
    print("Result:", result) 
