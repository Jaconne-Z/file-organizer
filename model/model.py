
import sqlite3, hashlib

class Model:
    def query(doc_name: str) -> list[str] | None:
        link = sqlite3.connect('database/seeker.db')
        cursor = link.cursor()
        
        try:
            cursor.execute("SELECT docs FROM collections WHERE docs = ?", (doc_name,))
        except:
            print(LookupError("Invalid Query."))
        finally:
            response = list(cursor.fetchall())
            link.close()
            return response

    def register_doc(doc: str) -> None:
        link = sqlite3.connect('database/seeker.db')
        cursor = link.cursor()
        
        if doc in Model.query(doc):
            raise ValueError("File already in registry.")

        cursor.execute("INSERT INTO collections (docs) VALUES (?)", (doc,))
        link.commit()
        link.close()

    def change_database() -> None:
        link = sqlite3.connect('database/seeker.db')
        cursor = link.cursor()        
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS collections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                docs VARCHAR(30) NOT NULL,
                hash TEXT NOT NULL,
                login_date DEFAULT CURRENT_TIMESTAMP       
            )
        """)

        link.commit()
        link.close()
        
