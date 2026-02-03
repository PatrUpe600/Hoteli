import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo
import dbMethods

window = tk.Tk()
window.title("Write up a room")
window.geometry("360x600")
window.configure(bg="grey")

def services_info():
    food1 = ''
    food2 = ''
    food3 = ''

    if br.get() == 1:
        food1 = 'Yes'
    else:
        food1 = 'No'

    if lu.get() == 1:
        food2 = 'Yes'
    else:
        food2 = 'No'

    if di.get() == 1:
        food3 = 'Yes'
    else:
        food3 = 'No'

    texts = f"Breakfast: {food1}\nLunch: {food2}\nDinner: {food3}"

    return texts

def service_check():
    need_check=0

    if br.get() == 1:
        need_check+=1
    else:
        need_check+=0
    if lu.get() == 1:
        need_check+=1
    else:
        need_check+=0
    if di.get() == 1:
        need_check+=1
    else:
        need_check+=0

    return need_check

def inhabit_check():

    maxim=maxinhabitnumVari.get()
    inhabit=inhabitVari.get()

    if maxim<inhabit:
        showinfo(title='Error', message='Too many inhabitants in a room.')
    elif (nameVari.get()=='') or (surnameVari.get()==''):
        showinfo(title='Error', message='Missing full name.')
    elif (personkodsVari.get()==''):
        showinfo(title='Error', message='Missing personal code.')
    elif (phoneVari.get()==''):
        showinfo(title='Error', message='Missing phone number.')
    elif (roomnumVari.get()=='') or (floornumVari.get()=='') or (maxinhabitnumVari.get()==0):
        showinfo(title='Error', message='Missing room information.')
    elif (startdateVari.get()=='') or (enddateVari.get()==''):
        showinfo(title='Error', message='Missing rent duration.') 
    elif (rentpriceVari.get()==0):    
        showinfo(title='Error', message='Missing rent price.') 
    elif (inhabitVari.get()==0):    
        showinfo(title='Error', message='Missing inhabitant number.') 
    elif (service_check()!=0) and (foodpriceVari.get()==0):    
        showinfo(title='Error', message='Missing service fee.') 
    elif (service_check()==0) and (foodpriceVari.get()!=0):    
        showinfo(title='Error', message='Missing food services.') 
    else:
        text =f"Information:\nRent owner: {nameVari.get()} {surnameVari.get()}\nPersonal code: {personkodsVari.get()}\nPhone number: {phoneVari.get()}\n\nRoom: {roomnumVari.get()}, floor {floornumVari.get()}\nRent start date: {startdateVari.get()}\nRent end date: {enddateVari.get()}\nInhabitant number: {inhabitVari.get()}\nRent Price: {rentpriceVari.get()}\n\nServices:\n{services_info()}\nService fee: {foodpriceVari.get()}"
        showinfo(title='Result', message=text)
        makeTable()

def show_information():
    inhabit_check()


def save_fin():
    show_information()

def cancel():
    exit()


nameVari=tk.StringVar()
surnameVari=tk.StringVar()
personkodsVari=tk.StringVar()
phoneVari=tk.StringVar()

roomnumVari=tk.StringVar()
floornumVari=tk.StringVar()
maxinhabitnumVari=tk.IntVar()

startdateVari=tk.StringVar()
enddateVari=tk.StringVar()
rentpriceVari=tk.DoubleVar()

inhabitVari=tk.IntVar()
foodpriceVari=tk.DoubleVar()


ClientInfoLabel = tk.Label(window, text="Main Client Information", width=50, bg='red').grid(row=0, columnspan=2, pady=5, padx=5)

writeNameLabel = tk.Label(window, text="Enter Name", width=20).grid(row=1, column=0, padx=5)
writeSurnameLabel = tk.Label(window, text="Enter Surname", width=20).grid(row=1, column=1, padx=5)
enterName = tk.Entry(window, textvariable=nameVari).grid(row=2, column=0, padx=5)
enterSurname = tk.Entry(window, textvariable=surnameVari).grid(row=2, column=1, padx=5)

writePersonKodsLabel = tk.Label(window, text="Enter personal code", width=20).grid(row=3, column=0, pady=2)
writePhoneNumLabel = tk.Label(window, text="Enter Phone number", width=20).grid(row=3, column=1)
enterPersonKods = tk.Entry(window, textvariable=personkodsVari).grid(row=4, column=0)
enterPhoneNum = tk.Entry(window, textvariable=phoneVari).grid(row=4, column=1)


RoomInfoLabel = tk.Label(window, text="Room Information", width=50, bg='light blue').grid(row=5, columnspan=2, pady=5)

writeRoomNumLabel = tk.Label(window, text="Enter Room Number", width=20).grid(row=6, column=0)
writeFloorNumLabel = tk.Label(window, text="Enter Floor number", width=20).grid(row=6, column=1)
enterRoomNum = tk.Entry(window, textvariable=roomnumVari).grid(row=7, column=0)
enterFloorNum = tk.Entry(window, textvariable=floornumVari).grid(row=7, column=1)

writeMaxInhabitNumLabel = tk.Label(window, text="Enter Max Inhabit. Number", width=20).grid(row=8, column=0, pady=2)
enterMaxInhabitNum = tk.Entry(window, textvariable=maxinhabitnumVari).grid(row=9, column=0)


RentInfoLabel = tk.Label(window, text="Rent Information", width=50, bg='yellow').grid(row=10, columnspan=2, pady=5)

writeStartDateLabel = tk.Label(window, text="Enter Start date", width=20).grid(row=11, column=0)
writeEndDateLabel = tk.Label(window, text="Enter End date", width=20).grid(row=11, column=1)
enterStartDate = tk.Entry(window, textvariable=startdateVari).grid(row=12, column=0)
enterEndDate = tk.Entry(window, textvariable=enddateVari).grid(row=12, column=1)

writeInhabitNumLabel = tk.Label(window, text="Enter Inhabitant Number", width=20).grid(row=13, column=0, pady=2)
writeRentPriceLabel = tk.Label(window, text="Enter Rent Price", width=20).grid(row=13, column=1)
enterInhabitNum = tk.Entry(window,textvariable=inhabitVari).grid(row=14, column=0)
enterRentPrice = tk.Entry(window, textvariable=rentpriceVari).grid(row=14, column=1)

br = tk.IntVar()
lu = tk.IntVar()
di = tk.IntVar()

chooseFoodServLabel = tk.Label(window, text="Choose Food services", width=50, bg="green").grid(row=15, columnspan=2, pady=5)

breakfast = ttk.Checkbutton(window, text='Breakfast', command=services_info, variable=br, onvalue=1, offvalue=0).grid(row=16, column=0,sticky='w', padx=15)
lunch = ttk.Checkbutton(window, text='Lunch', command=services_info, variable=lu, onvalue=1, offvalue=0).grid(row=17, column=0, sticky='w', padx=15)
dinner = ttk.Checkbutton(window, text='Dinner', command=services_info, variable=di, onvalue=1, offvalue=0).grid(row=18, column=0, sticky='w', padx=15)

writeFoodPriceLabel = tk.Label(window, text="Enter Service Food Price", width=20).grid(row=16, column=1)
enterFoodPrice = tk.Entry(window, textvariable=foodpriceVari).grid(row=17, column=1)

buttonSave = ttk.Button(window, text="Save", command=save_fin).grid(row=19, column=0, pady=20)
buttonExit = ttk.Button(window, text="Exit", command=exit).grid(row=19, column=1, pady=20)

import sqlite3

def makeTable():
    conn = sqlite3.connect('hoteli_16_09.db', timeout=10)
    c = conn.cursor()

    SQL_statement_client_table = """CREATE TABLE IF NOT EXISTS Klienti (
    klients_id INTEGER PRIMARY KEY AUTOINCREMENT,
    vards TEXT NOT NULL,
    uzvards TEXT NOT NULL,
    person_kods TEXT NOT NULL,
    telefon_nr TEXT NOT NULL
    );"""

    SQL_statement_istaba_table = """CREATE TABLE IF NOT EXISTS Istabas (
    istaba_id INTEGER PRIMARY KEY AUTOINCREMENT,
    numurs TEXT OT NULL,
    stavs TEXT NOT NULL,
    max_iemitnieku_skaits TEXT NOT NULL
    );"""

    SQL_statement_ire_table = """CREATE TABLE IF NOT EXISTS Iresanas (
    ire_id INTEGER PRIMARY KEY AUTOINCREMENT,
    iemitnieku_skaits TEXT NOT NULL,
    sakuma_datums TEXT NOT NULL,
    beigu_datums TEXT NOT NULL,
    cena REAL NOT NULL,
    istaba_id	TEXT NOT NULL,
	klients_id	TEXT NOT NULL,
	pakalpojums_id  TEXT NOT NULL
    );"""

    SQL_statement_pakalpojumi_table = """CREATE TABLE IF NOT EXISTS Pakalpojumi (
    pakalpojums_id INTEGER PRIMARY KEY AUTOINCREMENT,
    brokastis INTEGER NOT NULL,
    pusdienas INTEGER NOT NULL,
    vakarinas INTEGER NOT NULL,
    cena REAL NOT NULL
    );"""

    SQL_statement_client_add = ...

    SQL_statement_ire_add = ...

    SQL_statement_pakalpojumi_add = ...

    c.execute(SQL_statement_client_table)
    c.execute(SQL_statement_istaba_table)
    c.execute(SQL_statement_ire_table)
    c.execute(SQL_statement_pakalpojumi_table)

    c.execute("""
        INSERT INTO Pakalpojumi
        (brokastis, pusdienas, vakarinas, cena)
        VALUES (?, ?, ?, ?)
    """, (
        br.get(),
        lu.get(),
        di.get(),
        foodpriceVari.get()
    ))

    c.execute("""
        INSERT INTO Iresanas
        (iemitnieku_skaits, sakuma_datums, beigu_datums, cena, istaba_id, klients_id, pakalpojums_id)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        roomnumVari.get(),
        startdateVari.get(),
        enddateVari.get(),
        rentpriceVari.get(),
        ("0"),
        ("0"),
        ("0")
    ))

    c.execute("""
        INSERT INTO Istabas
        (numurs, stavs, max_iemitnieku_skaits)
        VALUES (?, ?, ?)
    """, (
        roomnumVari.get(),
        floornumVari.get(),
        maxinhabitnumVari.get()
    ))
    
    c.execute("""
        INSERT INTO Klienti
        (vards, uzvards, person_kods, telefon_nr)
        VALUES (?, ?, ?, ?)
    """, (
        nameVari.get(),
        surnameVari.get(),
        personkodsVari.get(),
        phoneVari.get(),
    ))

    conn.commit()    
    c.close()
    conn.close()



window.mainloop()


