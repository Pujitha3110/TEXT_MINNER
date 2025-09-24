import sqlite3

# Connect (creates tutorial.db if not exists)
con = sqlite3.connect("tutorial.db")

cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS Sentence_Database (
    sentence TEXT,
    score INTEGER, 
    sentiment TEXT  
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS word_list_database (
    word TEXT,
    sentiment TEXT,        
    is_available_in_dict BOOLEAN 
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS Analysis_database (
    total_sentences INTEGER,
    total_paras INTEGER,
    total_score INTEGER, 
    total_words INTEGER,
    total_negative_words INTEGER,
    total_positive_words INTEGER,
    total_dict_hits INTEGER,
    total_dict_miss INTEGER,
    total_positive_sentences INTEGER,
    total_negative_sentences INTEGER
)
""")

# Commit and close
con.commit()
con.close()

print("tables created successfully!")
