import mysql.connector
from db_config import db_config
from datetime import datetime

def check_card(card_id):
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("SELECT name, phone FROM users WHERE card_id=%s", (card_id,))
    user = cursor.fetchone()
    if user:
        name, phone = user
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute("INSERT INTO access_logs (card_id, timestamp) VALUES (%s, %s)", (card_id, timestamp))
        conn.commit()
        cursor.close()
        conn.close()
        return True, name, phone, timestamp
    cursor.close()
    conn.close()
    return False, None, None, None

