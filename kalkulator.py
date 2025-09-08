import tkinter as tk

okno = tk.Tk()
okno.title("kalkulator")
okno.geometry("600x600")
okno.configure(bg="#000000")


#Sekcja zmiennych

aktualna = ""   #wpisywana liczba
poprzednia = ""   #poprzednia wpisana liczba
value = ""  #zmienna funkcji obsługa_przycisku
operacja = "" #znak działania
# Sekcja wyświetlacza

# wyswietlacz działań
wyswietlacz = tk.Entry(okno, font=("Arial", 24),  
                         justify="right")

wyswietlacz.grid(row=0, column=0, columnspan=4, pady=10, padx=10)

# wyswietlacz wyniku
wyswietlacz_wynik = tk.Entry(okno, font=("Arial", 24),  
                         justify="right")

wyswietlacz_wynik.grid(row=1, column=0, columnspan=4, pady=10, padx=10)
#Sekcja funckji

def obsługa_przycisku(value):
    global aktualna 

    
    if aktualna == "0":
            aktualna = str(value)
    else:
        aktualna = aktualna + str(value)
    
    wyswietlacz.delete(0, tk.END)
    wyswietlacz.insert(0, aktualna)


def operacja_na_liczbie(sign):
    global operacja, poprzednia, aktualna
    operacja = sign

    wyswietlacz.delete(0, tk.END)
    wyswietlacz.insert(0, f"{aktualna} {operacja} ")
    if poprzednia != "":
        operacje = {
        "+": lambda x, y: x + y,
        "-": lambda x, y: x - y,
        "*": lambda x, y: x * y, 
        "/": lambda x, y: x / y  if y != 0 else "błąd",
        "x^y": lambda  x, y: pow(x,y)
        }
        liczba1 = float(poprzednia)
        liczba2 = float(aktualna)
        poprzednia = operacje[operacja](liczba1, liczba2)
        wyswietlacz_wynik.delete(0, tk.END)
        wyswietlacz_wynik.insert(0, f"{poprzednia}")
        aktualna = ""
    else:
        poprzednia = aktualna
        aktualna = ""

def reset():
    global operacja, poprzednia, aktualna
    aktualna = ""   
    poprzednia = ""   
    operacja = ""
    wyswietlacz_wynik.delete(0, tk.END)
    wyswietlacz.delete(0, tk.END)
    

#Sekcja przycjisków

ramka_licznik = tk.Frame(okno, bg="#f0f0f0")  # Tworzymy "pudełko" na elementy licznika
ramka_licznik.grid(pady=20)  # Umieszczamy ramkę w oknie 

for i in range(6,16):
    row = (i) // 3
    col = (i) % 3
    btn = tk.Button(okno, text=i-6, command=lambda x=i-6: obsługa_przycisku(x)) 
    btn.grid(row=row, column=col, padx=5, pady=5)



operatory = [
    ("+", 5, 1),    # (tekst, rząd, kolumna)
    ("-", 5, 2), 
    ("/", 2, 3), 
    ("*", 3, 3),
    ("x^y", 4, 3)
]

for op, row, col in operatory:
    btn = tk.Button(okno, text=op, 
                   command=lambda x=op: operacja_na_liczbie(x))
    btn.grid(row=row, column=col, padx=5, pady=5)

#reset
    btn = tk.Button(okno, text="C", command= reset) 
    btn.grid(row=5, column=3, padx=5, pady=5)

okno.mainloop()