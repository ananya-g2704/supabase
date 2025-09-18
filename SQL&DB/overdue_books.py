import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

sb: Client = create_client(url, key)

def overdue_books():
    return sb.table("overdue_books").select("*").execute().data

if __name__ == "__main__":
    print("Members with Overdue Books (>14 days):")
    for row in overdue_books():
        print(f"Member: {row['name']} | Book: {row['title']} | Borrowed on: {row['borrow_date']}")
