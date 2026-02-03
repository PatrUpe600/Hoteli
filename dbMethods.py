# import sqlite3

# def makeTable():
#     conn = sqlite3.connect('hoteli_16_09.db', timeout=10)
#     c = conn.cursor()

#     SQL_statement_client_table = """CREATE TABLE IF NOT EXISTS Klienti (
#     klients_id INTEGER PRIMARY KEY AUTOINCREMENT
#     vards TEXT NOT NULL
#     uzvards TEXT NOT NULL
#     person_kods TEXT NOT NULL
#     telefon_nr TEXT NOT NULL
#     );"""

#     SQL_statement_istaba_table = """CREATE TABLE IF NOT EXISTS Istabas (
#     istaba_id INTEGER PRIMARY KEY AUTOINCREMENT
#     numurs TEXT OT NULL
#     stavs TEXT NOT NULL
#     max_iemitnieku_skaits TEXT NOT NULL
#     );"""

#     SQL_statement_ire_table = """CREATE TABLE IF NOT EXISTS Iresanas (
#     ire_id INTEGER PRIMARY KEY AUTOINCREMENT
#     iemitnieku_skaits TEXT NOT NULL
#     sakuma_datums TEXT NOT NULL
#     beigu_datums TEXT NOT NULL
#     cena REAL NOT NULL
#     );"""

#     SQL_statement_pakalpojumi_table = """CREATE TABLE IF NOT EXISTS Pakalpojumi (
#     pakalpojums_id INTEGER PRIMARY KEY AUTOINCREMENT
#     brokastis INTEGER NOT NULL
#     pusdienas INTEGER NOT NULL
#     vakarinas INTEGER NOT NULL
#     cena REAL NOT NULL
#     );"""

#     SQL_statement_client_add = """
#         INSERT INTO Klienti
#         (vards, uzvards, person_kods, telefon_nr)
#         VALUES (?, ?, ?, ?)
#     """, (
#         nameVari.get(),
#         surnameVari.get(),
#         personkodsVari.get(),
#         phoneVari.get(),
#     )

#     SQL_statement_client_add = """
#         INSERT INTO Klienti
#         (vards, uzvards, person_kods, telefon_nr)
#         VALUES (?, ?, ?, ?)
#     """, (
#         nameVari.get(),
#         surnameVari.get(),
#         personkodsVari.get(),
#         hoteli.phoneVari.get()
#     )

#     SQL_statement_istaba_add = """
#         INSERT INTO Istabas
#         (numurs, stavs, max_iemitnieku_skaits)
#         VALUES (?, ?, ?)
#     """, (
#         roomnumVari.get(),
#         floornumVari.get(),
#         maxinhabitnumVari.get()
#     )

#     SQL_statement_ire_add = """
#         INSERT INTO Iresanas
#         (iemitnieku_skaits, sakuma_datums, beigu_datums, cena)
#         VALUES (?, ?, ?, ?)
#     """, (
#         roomnumVari.get(),
#         startdateVari.get(),
#         enddateVari.get(),
#         rentpriceVari.get()
#     )

#     SQL_statement_pakalpojumi_add = """
#         INSERT INTO Iresanas
#         (iemitnieku_skaits, sakuma_datums, beigu_datums, cena)
#         VALUES (?, ?, ?, ?)
#     """, (
#         br.get(),
#         lu.get(),
#         di.get(),
#         foodpriceVari.get()
#     )

#     c.execute(SQL_statement_client_table)
#     c.execute(SQL_statement_istaba_table)
#     c.execute(SQL_statement_ire_table)
#     c.execute(SQL_statement_pakalpojumi_table)

#     c.execute(SQL_statement_client_add)
#     c.execute(SQL_statement_istaba_add)
#     c.execute(SQL_statement_ire_add)
#     c.execute(SQL_statement_pakalpojumi_add)

#     conn.commit()    
#     c.close()
#     conn.close()