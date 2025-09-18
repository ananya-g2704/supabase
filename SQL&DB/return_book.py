# return_book.py
import os
from supabase import create_client, Client   # pip install supabase
from dotenv import load_dotenv               # pip install python-dotenv

# Load environment variables
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

sb: Client = create_client(url, key)

def return_book(member_id: int, book_id: int):
    """Call return_book RPC to safely return a book in one transaction."""
    try:
        resp = sb.rpc("return_book", {"p_member_id": member_id, "p_book_id": book_id}).execute()
        return resp.data
    except Exception as e:
        print("Error during return:", e)
        return None

if __name__ == "__main__":
    print("Return Book")
    try:
        member_id = int(input("Enter member ID: ").strip())
        book_id = int(input("Enter book ID: ").strip())
    except ValueError:
        print("Invalid input. IDs must be integers.")
        exit(1)

    result = return_book(member_id, book_id)
    if result == "Success":
        print(f"Book {book_id} successfully returned by member {member_id}")
    elif result == "No active borrow record found":
        print("No matching borrow record (maybe already returned?)")
    else:
        print("Failed to return book")
