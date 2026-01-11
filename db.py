import psycopg2

def get_connection():
    return psycopg2.connect(
        dbname="wlf_zus",
        user="postgres",
        password="8687",
        host="localhost",
        port="5432"
    )

def add_movie(name, link):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO movies (name, link) VALUES (%s, %s)",
        (name, link)
    )
    conn.commit()
    cur.close()
    conn.close()

def get_movie(name):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT link FROM movies WHERE name ILIKE %s",
        (name,)
    )
    result = cur.fetchone()
    cur.close()
    conn.close()
    return result[0] if result else None

# TEST CONNECTION
if __name__ == "__main__":
    try:
        conn = get_connection()
        print("✅ Connected to database successfully!")
        conn.close()
    except Exception as e:
        print("❌ Connection error:", e)

