import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def update_member(member_id, name=None, email=None):
    payload = {}
    if name:
        payload["name"] = name
    if email:
        payload["email"] = email
    if not payload:
        print("Nothing to update.")
        return None
    resp = sb.table("members").update(payload).eq("member_id", member_id).execute()
    return resp.data

if __name__ == "__main__":
    member_id = int(input("Enter member ID: ").strip())
    name = input("Enter new name (leave blank to skip): ").strip()
    email = input("Enter new email (leave blank to skip): ").strip()
    updated = update_member(member_id, name if name else None, email if email else None)
    print("Updated:", updated)
