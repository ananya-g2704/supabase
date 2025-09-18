import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

# Function to update stock
def update_stock(sku, new_stock):
    resp = sb.table("product").update({"stock": new_stock}).eq("sku", sku).execute()
    return resp.data

if __name__ == "__main__":
    sku = input("Enter SKU of the product to update stock: ").strip()
    new_stock = int(input("Enter new stock value: ").strip())

    updated = update_stock(sku, new_stock)
    print("Updated stock:", updated)
