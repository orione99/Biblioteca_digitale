#CREO UNA BIBLIOTECA DIGITALE E LE SUE FUNZIONI:

#Definisco la classe libro e i suoi attributi: 
class Libro:
    def __init__(self,titolo,autore,anno,copie):
        self.titolo = titolo
        self.autore = autore
        self.anno = anno
        self.copie = copie
    
    def info(self):
            return(f'{self.titolo} - {self.autore} - {self.anno} - Copie: {self.copie}')

#Definisco la classe utente e i suoi attributi
class Utente:
    def __init__(self,nome,eta,id_utente):
        self.nome = nome
        self.eta = eta
        self.id_utente = id_utente
    
    def scheda(self):
        print(f'Nome: {self.nome} - Età: {self.eta} - ID utente: {self.id_utente}')

#Definisco la classe prestito e i suoi attirbuti 
class Prestito:
    def __init__(self, utente, libro, giorni):
        self.utente = utente    
        self.libro = libro     
        self.giorni = giorni   
    
    def dettagli(self):
        return (f"Utente: {self.utente.nome} (ID: {self.utente.id_utente})\n"
                f"Libro: {self.libro.titolo} di {self.libro.autore} ({self.libro.anno})\n"
                f"Giorni del prestito: {self.giorni}")

#Definisco la funzione principale di prestito:
def presta_libro(utente,libro,giorni):
    if libro.copie >= 1:
        libro.copie -= 1
        prestito = Prestito(utente, libro, giorni)
        prestiti.append(prestito)
        print(f"Prestito effettuato: {utente.nome} ha preso '{libro.titolo}' per {giorni} giorni.\n")
    else:
        print(f'{libro.titolo} non è disponibile')

#Lista prestiti:
prestiti = []

#Test
libro1 = Libro("La fattoria degli animali", "George Orwell", 1945, 10)
libro2 = Libro("1984", "George Orwell", 1949, 5)
libro3 = Libro("Il piccolo principe", "Antoine de Saint-Exupéry", 1943, 8)
libro4 = Libro("Il nome della rosa", "Umberto Eco", 1980, 3)
libro5 = Libro("Harry Potter e la pietra filosofale", "J.K. Rowling", 1997, 12)

# --- CREAZIONE UTENTI --- 
utente1 = Utente("Giovanni", 25, 1)
utente2 = Utente("Erika", 22, 2)
utente3 = Utente("Luca", 30, 3)

# --- SIMULAZIONE DI 3 PRESTITI --- 
presta_libro(utente1, libro1, 15)
presta_libro(utente2, libro2, 7)
presta_libro(utente3, libro1, 10)  # Giovanni e Luca prendono lo stesso libro
print('-----')

# --- Elenco copie disponibili per libro ---
print("ELENCO AGGIORNATO DELLE COPIE DISPONIBILI: ")
for libro in [libro1, libro2, libro3, libro4, libro5]:
    print(libro.info())
print('-----')

# --- DETTAGLI PRESTITI --- 
print("DETTAGLI DEI PRESTITI EFFETTUATI: ")
for p in prestiti:
    print(p.dettagli())
print("-----")