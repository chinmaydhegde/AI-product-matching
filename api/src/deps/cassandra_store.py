from cassandra.cluster import Cluster

class CassandraStore:
    def __init__(self, host: str, keyspace: str):
        self.cluster = Cluster([host])
        self.session = self.cluster.connect()
        self.session.execute(f"""
            CREATE KEYSPACE IF NOT EXISTS {keyspace}
            WITH replication = {'class': 'SimpleStrategy', 'replication_factor': '1'};
        """)
        self.session.set_keyspace(keyspace)
        self.session.execute("""
            CREATE TABLE IF NOT EXISTS categories (
              category text PRIMARY KEY,
              description text
            );
        """)

    def upsert_product(self, product_id: str, metadata: dict):
        """Store product metadata with vector embedding"""
        self.session.execute("""
            INSERT INTO products (product_id, name, category, price, image_path, embedding)
            VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                product_id,
                metadata.get('name'),
                metadata.get('category'),
                metadata.get('price'),
                metadata.get('image_path'),
                metadata.get('embedding')
            ))
