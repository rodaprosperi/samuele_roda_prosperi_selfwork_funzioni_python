import math
import random
from datetime import datetime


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
print("Esercizio 4 ")


# Esercizio 5
# Definisci una funzione chiamata iniziali() che trasformi un nome nelle sue iniziali (ES. "Tizio Caio" -> "T.C.")
def iniziali(nome):
    risultato = ""
    parole = nome.split()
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
print("Esercizio 6 ")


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
print("Esercizio 8 ")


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


# Esercizio 11
# Scrivi una funzione con un max e un min, più altri 3 parametri (n1, n2, n3) che stampino 3 stringhe con frasi diverse se multipli. Se no stampi il numero.
# ES: multipli(0, 10, 3, 2, 5)
def multipli(min, max, n1, n2, n3):
    for i in range(min, max + 1):
        if i % n1 == 0:
            print(f"{i} è multiplo di {n1}")
        elif i % n2 == 0:
            print(f"{i} è multiplo di {n2}")
        elif i % n3 == 0:
            print(f"{i} è multiplo di {n3}")
        else:
            print(i)


multipli(0, 10, 3, 2, 5)
print("Esercizio 11 ")


# Esercizio 12
# Scrivi una funzione chiamata sommaMedia() che calcoli la somma e la media di tre numeri assegnati.
# Se la somma è pari ritornare la somma, altrimenti ritornare la media.
def sommaMedia(a, b, c):
    somma = a + b + c
    media = somma / 3
    if somma % 2 == 0:
        return somma
    else:
        return media


assert sommaMedia(1, 2, 3) == 6, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert sommaMedia(3, 3, 3) == 3, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 12 ")


# Esercizio 13
# Scrivi un programma che calcoli i giorni mancanti fino a capodanno:
def giorni_mancanti():
    oggi = datetime.now()
    capodanno = datetime(oggi.year + 1, 1, 1)
    return (capodanno - oggi).days


print(f"Mancano {giorni_mancanti()} giorni a Capodanno")
print("Esercizio 13 ")


# Esercizio 14
# Scrivi una funzione chiamata fattoriale() che calcoli in maniera iterativa (usando un ciclo) il fattoriale di un numero preso in input.
def fattoriale(n):
    risultato = 1
    for i in range(2, n + 1):
        risultato *= i
    return risultato


assert fattoriale(5) == 120, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert fattoriale(9) == 362880, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 14 ")


# Esercizio 15
# Scrivere una funzione randomNumbers(n, min, max) che generi una lista formata da n numeri interi random, fra un min ed un max.
def randomNumbers(n, min, max):
    return [random.randint(min, max) for _ in range(n)]


test = randomNumbers(100, 3, 5)
for n in test:
    assert n > 2 and n < 6, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 15 ")


# Esercizio 16
# Crea una funzione randomNumbersPari(n) che generi N numeri random interi tra 1 e 100 e creare una lista formata dai soli numeri pari generati.
def randomNumbersPari(n):
    return [num for _ in range(n) if (num := random.randint(1, 100)) % 2 == 0]


test = randomNumbersPari(100)
for n in test:
    assert n % 2 == 0, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 16 ")


# Esercizio 17
# Scrivi una Funzione che data una lista di numeri, calcoli la media dei valori e restituisca in output la media e tutti i valori minori della media.
# Esempio: Input: a = [3, 5, 10, 2, 8] -> Output: media = 5.6, valori minori = [3, 5, 2]
def media_valori_minori(lista):
    media = sum(lista) / len(lista)
    valori_minori = [x for x in lista if x < media]
    return media, valori_minori


media_calc, minori_calc = media_valori_minori([3, 5, 10, 2, 8])
print(f"media = {media_calc}, valori minori = {minori_calc}")
print("Esercizio 17 ")


# Esercizio 18
# Scrivi una funzione nCifre(n) che dato un numero intero (massimo 9999) conti da quante cifre è formato.
# Esempi: numero = 9 -> return "1 cifra" | numero = 245 -> return "3 cifre"
def nCifre(n):
    if n < 10:
        return "1 cifra"
    elif n < 100:
        return "2 cifre"
    elif n < 1000:
        return "3 cifre"
    elif n < 10000:
        return "4 cifre"
    else:
        return "Numero troppo grande"


assert nCifre(2) == "1 cifra", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert nCifre(33) == "2 cifre", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert nCifre(478) == "3 cifre", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 18 ")


# Esercizio 19
# Crea una funzione riduci(list1, list2, operazione) che date due liste di 10 elementi ed il tipo di operazione aritmetica da effettuare
# ("addizione", "sottrazione", "moltiplicazione", "divisione"), esegua il calcolo tra ogni elemento e salvi i risultati in una terza lista.
def riduci(list1, list2, operazione):
    result = []
    for a, b in zip(list1, list2):
        if operazione == "addizione":
            result.append(a + b)
        elif operazione == "sottrazione":
            result.append(a - b)
        elif operazione == "moltiplicazione":
            result.append(a * b)
        elif operazione == "divisione":
            if b != 0:
                result.append(a / b)
            else:
                result.append(None)  # Gestione divisione per zero
    return result


assert riduci([3, 7, 2, 5, 8, 1, 2, 5, 6, 4], [9, 3, 1, 4, 7, 6, 5, 10, 1, 5], "addizione") == [12, 10, 3, 9, 15, 7, 7, 15, 7, 9], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 19 ")


# Esercizio 20
# Scrivere una funzione longerWord(string) che accetti una stringa e restituisca la parola più lunga.
def longerWord(string):
    parole = string.split()
    parola_piu_lunga = max(parole, key=len)
    return parola_piu_lunga


assert longerWord("ciao a tutti") == "tutti", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 20 ")


# Esercizio 21
# Scrivere una funzione contaVocali(stringa) che assegnata una stringa, restituisca il numero di vocali presenti. (attenzione alle maiuscole!).
def contaVocali(stringa):
    vocali = "aeiou"
    conta = 0
    for carattere in stringa.lower():
        if carattere in vocali:
            conta += 1
    return conta


assert contaVocali("ciAo") == 3, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 21 ")


# Esercizio 22
# Scrivere una funzione sommaNaturali(n) che, assegnato un numero, calcoli la somma di tutti i numeri naturali da 1 fino al numero assegnato. Esempio 4 ==> 1+2+3+4 = 10.
# HINT: Gauss potrebbe venirci in aiuto
def sommaNaturali(n):
    return n * (n + 1) // 2


assert sommaNaturali(4) == 10, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert sommaNaturali(10) == 55, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 22 ")


# Esercizio 23
# Data una lista di numeri, crea una funzione isEven(list) che sommi tutti gli elementi contenuti e restituisca True se la loro somma è pari,
# altrimenti restituisca False
def isEven(lista):
    return sum(lista) % 2 == 0


assert isEven([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]) == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isEven([1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 23 ")


# Esercizio 24
# Scrivi una funzione century(anno) che dato l'anno corrente restituisca in che secolo ci troviamo
def century(anno):
    return (anno - 1) // 100 + 1


assert century(2024) == 21, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert century(1999) == 20, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 24 ")


# Esercizio 25
# Crea una funzione boolTranslate(bool) che dato un booleano restituisca 'Yes' se il booleano é True, altrimenti 'No'.
def boolTranslate(valore):
    return "Yes" if valore else "No"


assert boolTranslate(False) == "No", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert boolTranslate(True) == "Yes", "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 25 ")


# Esercizio 26
# Data una lista di numeri interi crea una funzione countPositivesSumNegatives(list) che:
# restituisca un list dove il primo elemento è il numero di positivi ed il secondo è il numero di negativi.
# 0 non è considerato ne positivo ne negativo, se la list è vuota oppure null restituire una lista vuota.
def countPositivesSumNegatives(lista):
    if not lista:
        return []
    positivi = 0
    somma_negativi = 0
    for numero in lista:
        if numero > 0:
            positivi += 1
        elif numero < 0:
            somma_negativi += numero
    return [positivi, somma_negativi]


assert countPositivesSumNegatives([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -11, -12, -13, -14, -15]) == [10, -65], "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 26 ")


# Esercizio 27
# Scrivi una funzione includes(list, el) che:
# a partire da un elemento e una lista di elementi dica in output se l'elemento passato sia presente o meno nella lista
# (nonostante possiamo comunque ottenere questa informazione con l'operatore "in").
def includes(lista, el):
    for elemento in lista:
        if elemento == el:
            return True
    return False


assert includes([20, "banana", True], "banana") == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 27 ")


# Esercizio 28
# Scrivi una funzione indexOf(list, el) che:
# data una lista e un elemento, qualora l'elemento sia presente nella lista, il programma dovrà comunicarci l'indice dell'elemento
# altrimenti retituisca -1
# (nonostante possiamo comunque ottenere questa informazione con il metodo "index()").
def indexOf(lista, el):
    for indice, elemento in enumerate(lista):
        if elemento == el:
            return indice
    return -1


assert indexOf([20, "banana", True], "banana") == 1, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert indexOf([20, "banana", True], "pesca") == -1, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 28 ")


# Esercizio 29
# Scrivi una semplice funzione che, data una lista di numeri, fornisca in output un istogramma basato su questi numeri, usando asterischi per disegnarlo.
def istogramma(lista):
    for numero in lista:
        print("*" * numero)
        print()


istogramma([3, 7, 9, 5])
print("Esercizio 29 ")


# Esercizio 30
# Scrivi una funzione isPalindrome(string) che prenda in input una stringa e restituisca TRUE se è palindroma, FALSE se non lo è.
# Attenzione a spazi, segni di punteggiatura e maiuscole
def isPalindrome(string):
    pulita = "".join(c.lower() for c in string if c.isalnum())
    return pulita == pulita[::-1]


assert isPalindrome("Ab ./B a") == True, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
assert isPalindrome("Hackademy") == False, "Valore restituito non corretto. Se vedi un NameError, vuol dire che la variabile o la funzione non è stata creata o é stato dato il nome sbagliato."
print("Esercizio 30 ")
