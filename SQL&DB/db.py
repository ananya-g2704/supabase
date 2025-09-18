import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

load_dotenv()
DB_URL = os.getenv("https://lbnpwbadakbkxsrxinhw.supabase.co")

def get_conn():
    return psycopg2.connect(DB_URL, cursor_factory=RealDictCursor)
