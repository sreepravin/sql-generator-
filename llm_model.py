from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

schema = """
Table: insurance
Columns:
- age (integer): Age of the person
- sex (character varying): Gender (male/female)
- bmi (numeric): Body Mass Index
- children (integer): Number of children/dependents
- smoker (character varying): Smoking status (yes/no)
- region (character varying): Geographic region (southwest, southeast, northwest, northeast)
- charges (numeric): Insurance charges/premium
"""

def text_to_sql(user_text):
    prompt = f"""
    Convert English to PostgreSQL SQL.

    Schema:
    {schema}

    Only SELECT queries. No explanation.

    User: {user_text}
    """

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt
    )

    # Clean up the response - remove markdown code blocks
    sql_text = response.text.strip()
    if sql_text.startswith('```sql'):
        sql_text = sql_text[6:]
    if sql_text.startswith('```'):
        sql_text = sql_text[3:]
    if sql_text.endswith('```'):
        sql_text = sql_text[:-3]
    
    return sql_text.strip()
