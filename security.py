def is_safe(sql):
    forbidden = ["DROP", "DELETE", "UPDATE", "ALTER", "TRUNCATE"]
    return not any(word in sql.upper() for word in forbidden)
