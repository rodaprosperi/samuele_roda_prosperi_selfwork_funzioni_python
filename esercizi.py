import math
import random


# Esercizio 1
# Crea una funzione chiamata area_cerchio() che restituisca l’area di un cerchio dato il suo raggio.



def area_cerchio(raggio):
    return math.pi * raggio ** 2
assert area_cerchio(2) == 12.566370614359172, "Area restituita non corretta."
print("Esercizio 1 ")


# Esercizio 2
# Crea una funzione chiamata ipotenusa() che restituisca l’ipotenusa di un triangolo rettangolo dati i suoi cateti.

def ipotenusa(c1, c2):
    return math.sqrt(c1 ** 2 + c2 ** 2)

assert ipotenusa(3, 4) == 5, "Ipotenusa restituita non corretta."
print("Esercizio 2 ")


# Esercizio 3
# Scrivere una funzione chiamata rand() che generi un numero random intero fra un min e un max assegnati (compresi).

def rand(min, max):
    return random.randint(min, max)

test = rand(1, 3)
assert test == 1 or test == 2 or test == 3, "Valore restituito non corretto."
print("Esercizio 3 ")


# Esercizio 4
# Scrivi una funzione che permetta di stampare tutti i numeri da 0 a 100:

def stampa_numeri():
    for i in range(101):
        print(i)

stampa_numeri()


# Esercizio 5
# Definisci una funzione chiamata iniziali() che trasformi un nome nelle sue iniziali (ES. "Tizio Caio" -> "T.C.")

def iniziali(nome):
    risultato = ""
    parole = nome.split(" ")
    for parola in parole:
        risultato += parola[0].upper() + "."
    return risultato

assert iniziali("Tizio Caio") == "T.C.", "Valore restituito non corretto."
print("Esercizio 5 ")

# Esercizio 6
# Scrivere una funzione isTriangle() che, assegnati 3 numeri, restituisca True se possono essere i lati di un triangolo, False altrimenti.

def isTriangle(a, b, c):
    return a + b > c and a + c > b and b + c > a


assert isTriangle(1, 1, 1) == True, "Valore restituito non corretto."
assert isTriangle(1, 99, 1) == False, "Valore restituito non corretto."
print("Esercizio 6")


# Esercizio 7
# CONGETTURA DI COLLATZ: preso un numero naturale > 1, se pari dividilo per 2, se dispari moltiplica per 3 e aggiungi 1, fino ad arrivare a 1.
# Scrivi una funzione collatz() che ritorni una lista con il valore calcolato ad ogni iterazione.


def collatz(n):
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence


assert collatz(10) == [10, 5, 16, 8, 4, 2, 1], "Valore restituito non corretto."
print("Esercizio 7 ")


# Esercizio 8
# FIZZ BUZZ: Scrivere un programma che stampi in console tutti i numeri da 1 a 100
# ("Fizz" se multiplo di 3, "Buzz" se multiplo di 5, "FizzBuzz" se multiplo di entrambi).

def fizzbuzz():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)

fizzbuzz()


# Esercizio 9
# Scrivere una funzione chiamata fibonacci() che, assegnato un numero n, ritorni la successione di Fibonacci fino all'n-simo numero come lista.


def fibonacci(n):
    sequence = [0, 1]
    for _ in range(2, n):
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:n]


assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34], "Valore restituito non corretto."
print("Esercizio 9 ")


# Esercizio 10
# Scrivere una funzione isPrime() che, assegnato un numero n, ritorni True se è primo, False altrimenti.
# SCRIVI IL TUO CODICE A PARTIRE DA QUA

def isPrime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

assert isPrime(37) == True, "Valore restituito non corretto."
assert isPrime(83) == True, "Valore restituito non corretto."
assert isPrime(85) == False, "Valore restituito non corretto."
print("Esercizio 10 ")