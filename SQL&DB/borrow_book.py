# borrow_book.py
import os
from supabase import create_client, Client   # pip install supabase
from dotenv import load_dotenv               # pip install python-dotenv

# Load env vars
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

sb: Client = create_client(url, key)

def borrow_book(member_id: int, book_id: int):
    """Call borrow_book RPC to borrow a book safely in one transaction."""
    try:
        resp = sb.rpc("borrow_book", {"p_member_id": member_id, "p_book_id": book_id}).execute()
        return resp.data
    except Exception as e:
        print("Error during borrow:", e)
        return None

if __name__ == "__main__":
    print("Borrow Book")
    try:
        member_id = int(input("Enter member ID: ").strip())
        book_id = int(input("Enter book ID: ").strip())
    except ValueError:
        print("Invalid input. IDs must be integers.")
        exit(1)

    result = borrow_book(member_id, book_id)
    if result == "Success":
        print(f"Book {book_id} borrowed successfully by member {member_id}")
    elif result in ("Book not available", "Book not found"):
        print(f"{result}")
    else:
        print("Failed to borrow book")
