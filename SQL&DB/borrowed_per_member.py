import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

sb: Client = create_client(url, key)

def borrowed_per_member():
    return sb.table("borrowed_per_member").select("*").execute().data

if __name__ == "__main__":
    print("Total Books Borrowed per Member:")
    for row in borrowed_per_member():
        print(f"Member: {row['name']} | Total Borrowed: {row['total_borrowed']}")
