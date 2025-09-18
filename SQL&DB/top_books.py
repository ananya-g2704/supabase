import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

sb: Client = create_client(url, key)

def top_borrowed_books():
    return sb.table("top_books").select("*").execute().data

if __name__ == "__main__":
    print("Top 5 Most Borrowed Books:")
    for row in top_borrowed_books():
        print(f"{row['title']} (Borrowed {row['borrow_count']} times)")
