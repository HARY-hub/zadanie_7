class Uczen:
    def __init__(self, imie_nazwisko, klasa):
        self.imie_nazwisko = imie_nazwisko
        self.klasa = klasa
    
    def __str__(self):
        return f"Uczeń: {self.imie_nazwisko}, Klasa: {self.klasa}"

class Nauczyciel:
    def __init__(self, imie_nazwisko, przedmiot):
        self.imie_nazwisko = imie_nazwisko
        self.przedmiot = przedmiot
        self.klasy = []
    
    def dodaj_klase(self, klasa):
        if klasa and klasa not in self.klasy:
            self.klasy.append(klasa)
    
    def __str__(self):
        klasy_str = ", ".join(self.klasy) if self.klasy else "brak"
        return f"Nauczyciel: {self.imie_nazwisko}, Przedmiot: {self.przedmiot}, Klasy: {klasy_str}"

class Wychowawca:
    def __init__(self, imie_nazwisko, klasa):
        self.imie_nazwisko = imie_nazwisko
        self.klasa = klasa
    
    def __str__(self):
        return f"Wychowawca: {self.imie_nazwisko}, Klasa: {self.klasa}"

class BazaSzkolna:
    def __init__(self):
        self.uczniowie = []
        self.nauczyciele = []
        self.wychowawcy = []
    
    def dodaj_ucznia(self, uczen):
        self.uczniowie.append(uczen)
        print(f"Dodano ucznia: {uczen.imie_nazwisko}")
    
    def dodaj_nauczyciela(self, nauczyciel):
        self.nauczyciele.append(nauczyciel)
        print(f"Dodano nauczyciela: {nauczyciel.imie_nazwisko}")
    
    def dodaj_wychowawce(self, wychowawca):
        self.wychowawcy.append(wychowawca)
        print(f"Dodano wychowawcę: {wychowawca.imie_nazwisko}")
    
    def znajdz_uczniow_w_klasie(self, klasa):
        return [u for u in self.uczniowie if u.klasa == klasa]
    
    def znajdz_wychowawce_klasy(self, klasa):
        for w in self.wychowawcy:
            if w.klasa == klasa:
                return w
        return None
    
    def znajdz_ucznia(self, imie_nazwisko):
        for u in self.uczniowie:
            if u.imie_nazwisko == imie_nazwisko:
                return u
        return None
    
    def znajdz_nauczyciela(self, imie_nazwisko):
        for n in self.nauczyciele:
            if n.imie_nazwisko == imie_nazwisko:
                return n
        return None
    
    def znajdz_wychowawce(self, imie_nazwisko):
        for w in self.wychowawcy:
            if w.imie_nazwisko == imie_nazwisko:
                return w
        return None

def proces_tworzenia(baza):
    while True:
        print("\n--- Tworzenie użytkowników ---")
        print("Dostępne opcje: uczeń, nauczyciel, wychowawca, koniec")
        opcja = input("Wybierz opcję: ").strip().lower()
        
        if opcja == "koniec":
            print("Powrót do menu głównego.")
            break
        
        elif opcja == "uczeń":
            print("\n--- Tworzenie ucznia ---")
            imie_nazwisko = input("Podaj imię i nazwisko ucznia: ").strip()
            klasa = input("Podaj nazwę klasy (np. 3C): ").strip()
            
            if imie_nazwisko and klasa:
                uczen = Uczen(imie_nazwisko, klasa)
                baza.dodaj_ucznia(uczen)
            else:
                print("Błąd: Wszystkie pola są wymagane.")
        
        elif opcja == "nauczyciel":
            print("\n--- Tworzenie nauczyciela ---")
            imie_nazwisko = input("Podaj imię i nazwisko nauczyciela: ").strip()
            przedmiot = input("Podaj nazwę przedmiotu: ").strip()
            
            if imie_nazwisko and przedmiot:
                nauczyciel = Nauczyciel(imie_nazwisko, przedmiot)
                print("Podaj nazwy klas prowadzonych przez nauczyciela (zatwierdź Enterem, pusty wiersz aby zakończyć):")
                
                while True:
                    klasa = input("Klasa: ").strip()
                    if not klasa:
                        break
                    nauczyciel.dodaj_klase(klasa)
                
                baza.dodaj_nauczyciela(nauczyciel)
            else:
                print("Błąd: Imię, nazwisko i przedmiot są wymagane.")
        
        elif opcja == "wychowawca":
            print("\n--- Tworzenie wychowawcy ---")
            imie_nazwisko = input("Podaj imię i nazwisko wychowawcy: ").strip()
            klasa = input("Podaj nazwę prowadzonej klasy: ").strip()
            
            if imie_nazwisko and klasa:
                wychowawca = Wychowawca(imie_nazwisko, klasa)
                baza.dodaj_wychowawce(wychowawca)
            else:
                print("Błąd: Wszystkie pola są wymagane.")
        
        else:
            print("Nieznana opcja. Spróbuj ponownie.")

def proces_zarzadzania(baza):
    while True:
        print("\n--- Zarządzanie użytkownikami ---")
        print("Dostępne opcje: klasa, uczen, nauczyciel, wychowawca, koniec")
        opcja = input("Wybierz opcję: ").strip().lower()
        
        if opcja == "koniec":
            print("Powrót do menu głównego.")
            break
        
        elif opcja == "klasa":
            print("\n--- Wyświetlanie klasy ---")
            klasa = input("Podaj nazwę klasy: ").strip()
            
            uczniowie = baza.znajdz_uczniow_w_klasie(klasa)
            wychowawca = baza.znajdz_wychowawce_klasy(klasa)
            
            print(f"\nKlasa: {klasa}")
            
            if wychowawca:
                print(f"Wychowawca: {wychowawca.imie_nazwisko}")
            else:
                print("Wychowawca: Nie przypisano")
            
            if uczniowie:
                print(f"\nUczniowie ({len(uczniowie)}):")
                for i, uczen in enumerate(uczniowie, 1):
                    print(f"{i}. {uczen.imie_nazwisko}")
            else:
                print("\nBrak uczniów w tej klasie.")
        
        elif opcja == "uczen":
            print("\n--- Plan zajęć ucznia ---")
            imie_nazwisko = input("Podaj imię i nazwisko ucznia: ").strip()
            
            uczen = baza.znajdz_ucznia(imie_nazwisko)
            if uczen:
                print(f"\nUczeń: {uczen.imie_nazwisko}, Klasa: {uczen.klasa}")
                print("\nLekcje:")
                
                znaleziono = False
                for nauczyciel in baza.nauczyciele:
                    if uczen.klasa in nauczyciel.klasy:
                        print(f"- {nauczyciel.przedmiot} (prowadzi: {nauczyciel.imie_nazwisko})")
                        znaleziono = True
                
                if not znaleziono:
                    print("Brak przypisanych lekcji.")
            else:
                print("Nie znaleziono ucznia.")
        
        elif opcja == "nauczyciel":
            print("\n--- Klasy nauczyciela ---")
            imie_nazwisko = input("Podaj imię i nazwisko nauczyciela: ").strip()
            
            nauczyciel = baza.znajdz_nauczyciela(imie_nazwisko)
            if nauczyciel:
                print(f"\nNauczyciel: {nauczyciel.imie_nazwisko}, Przedmiot: {nauczyciel.przedmiot}")
                
                if nauczyciel.klasy:
                    print("Prowadzone klasy:")
                    for klasa in nauczyciel.klasy:
                        print(f"- {klasa}")
                else:
                    print("Nie prowadzi żadnych klas.")
            else:
                print("Nie znaleziono nauczyciela.")
        
        elif opcja == "wychowawca":
            print("\n--- Uczniowie wychowawcy ---")
            imie_nazwisko = input("Podaj imię i nazwisko wychowawcy: ").strip()
            
            wychowawca = baza.znajdz_wychowawce(imie_nazwisko)
            if wychowawca:
                uczniowie = baza.znajdz_uczniow_w_klasie(wychowawca.klasa)
                
                print(f"\nWychowawca: {wychowawca.imie_nazwisko}, Klasa: {wychowawca.klasa}")
                
                if uczniowie:
                    print(f"Uczniowie ({len(uczniowie)}):")
                    for i, uczen in enumerate(uczniowie, 1):
                        print(f"{i}. {uczen.imie_nazwisko}")
                else:
                    print("Brak uczniów w klasie.")
            else:
                print("Nie znaleziono wychowawcy.")
        
        else:
            print("Nieznana opcja. Spróbuj ponownie.")

def main():
    baza = BazaSzkolna()
    print("=== System zarządzania bazą szkolną ===")
    
    while True:
        print("\n--- Menu główne ---")
        print("Dostępne komendy: utwórz, zarządzaj, koniec")
        komenda = input("Wpisz komendę: ").strip().lower()
        
        if komenda == "koniec":
            print("Dziękujemy za korzystanie z programu. Do widzenia!")
            break
        
        elif komenda == "utwórz":
            proces_tworzenia(baza)
        
        elif komenda == "zarządzaj":
            if not baza.uczniowie and not baza.nauczyciele and not baza.wychowawcy:
                print("Baza jest pusta. Najpierw dodaj użytkowników.")
            else:
                proces_zarzadzania(baza)
        
        else:
            print("Nieznana komenda. Spróbuj ponownie.")

if __name__ == "__main__":
    main()