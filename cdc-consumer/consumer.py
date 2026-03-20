import psycopg2
import psycopg2.extras
import requests

DB_HOST = "postgres"
DB_NAME = "products_db"
DB_USER = "postgres"
DB_PASS = "postgres"

MEILI_URL = "http://meilisearch:7700/indexes/products/documents"

def send_to_meili(product):
    try:
        requests.post(MEILI_URL, json=[product])

        requests.post("http://api:8000/push-event", json={
            "table": "products",
            "operation": "INSERT",
            "timestamp": "now"
        })

        print("Indexed:", product, flush=True)

    except Exception as e:
        print("Error:", e, flush=True)

def main():
    print("Starting REAL CDC consumer...", flush=True)

    conn = psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        connection_factory=psycopg2.extras.LogicalReplicationConnection
    )

    cur = conn.cursor()

    try:
        cur.create_replication_slot("my_slot", output_plugin="pgoutput")
        print("Replication slot created", flush=True)
    except Exception:
        print("Slot already exists", flush=True)

    cur.start_replication(
        slot_name="my_slot",
        options={"proto_version": "1", "publication_names": "my_publication"}
    )

    def consume(msg):
        print("Received WAL data", flush=True)

        # For now, just fetch latest products
        normal_conn = psycopg2.connect(
            host=DB_HOST,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASS
        )
        normal_cur = normal_conn.cursor()

        normal_cur.execute("""
        SELECT product_id, name, description, price FROM products
        """)

        rows = normal_cur.fetchall()

        for row in rows:
            product = {
                "id": row[0],
                "name": row[1],
                "description": row[2],
                "price": float(row[3])
            }
            send_to_meili(product)

        normal_conn.close()

        msg.cursor.send_feedback(flush_lsn=msg.data_start)

    cur.consume_stream(consume)

if __name__ == "__main__":
    main()