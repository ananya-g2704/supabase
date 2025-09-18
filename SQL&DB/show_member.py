import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def show_member(member_id):
    member_resp = sb.table("members").select("*").eq("member_id", member_id).execute()
    if not member_resp.data:
        return None

    borrowed_resp = sb.table("borrow_records")\
        .select("record_id, book_id, borrow_date, return_date, books(title, author)")\
        .eq("member_id", member_id).execute()

    return {
        "member": member_resp.data[0],
        "borrowed_books": borrowed_resp.data
    }

if __name__ == "__main__":
    member_id = int(input("Enter member ID: ").strip())
    result = show_member(member_id)
    if not result:
        print("Member not found.")
    else:
        m = result['member']
        print(f"Member ID: {m['member_id']}, Name: {m['name']}, Email: {m['email']}")
        borrowed = result['borrowed_books']
        if not borrowed:
            print("No borrowed books.")
        else:
            print("Borrowed Books:")
            for b in borrowed:
                print(f"Record ID: {b['record_id']}, Book ID: {b['book_id']}, Title: {b['books']['title']}, Author: {b['books']['author']}, Borrowed: {b['borrow_date']}, Returned: {b['return_date']}")
