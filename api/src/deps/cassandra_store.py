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

    def upsert_category(self, category: str, description: str = ""):
        self.session.execute(
            "INSERT INTO categories (category, description) VALUES (%s, %s)",
            (category, description)
        )
