from llm_model import text_to_sql
from security import is_safe
from executor import run_query

def process(user_text):
    sql = text_to_sql(user_text)

    if is_safe(sql):
        result = run_query(sql)
        return sql, result
    else:
        return sql, "Blocked unsafe query"
