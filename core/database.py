import sqlite3
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent  # zawsze wskazuje na ~/Pulpit/wisielec

class Database: 
    def __init__(self, db_path: Path | str = BASE_DIR / "data" / "database.db"):
        self.con = sqlite3.connect(db_path)

        self._init_database()

    

    def _init_database(self):
    
        with self.con:
            self.con.execute("""
                CREATE TABLE IF NOT EXISTS words (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    word TEXT NOT NULL
                )
            """)
            self.con.execute("""
                CREATE TABLE IF NOT EXISTS result (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nick TEXT NOT NULL,
                    score INTEGER NOT NULL
                )
            """)

        #sprawdzanie czy baza danych nie jest pusta
        count = self.con.execute("SELECT COUNT(*) FROM words").fetchone()[0]
        if count == 0:
            self._import_data()


    def _import_data(self, json_pack: Path | str = BASE_DIR / "data" / "game_words.json"):
       
        with open(json_pack, "r", encoding="utf-8") as f:
            records = json.load(f)

        rows = []
        for category, word_list in records.items():
            for word in word_list:
                rows.append((category, word))  # pakuje do wyslanaia komenda excutemany

        with self.con:
            self.con.executemany("INSERT INTO words (category, word) VALUES (?, ?)", rows)
        
    
    def add_result_to_database(self, nick, score):

        val = (nick, score)
        with self.con:
            self.con.execute("INSERT INTO result (nick, score) VALUES (?, ?)", val)

    
    def top_winners(self, number=10):

        res = self.con.execute("SELECT nick, score FROM result ORDER BY score DESC LIMIT ?", (number, )).fetchall()
        return res

    def random_word(self, category):


        res = self.con.execute("SELECT word FROM words WHERE category = ? ORDER BY RANDOM() LIMIT 1 ",
            (category,)).fetchone()

        return res[0] if res else "PYTHON"

    
    def get_categories(self):
        
   
        res = self.con.execute("SELECT DISTINCT category FROM words").fetchall()
        return [x[0] for x in res]

    def close(self):
        self.con.close()
