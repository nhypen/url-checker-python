import requests
from datetime import datetime


def sprawdz_format_url(url):
    """Sprawdza czy URL zaczyna się od http:// lub https://"""
    return url.startswith(("http://", "https://"))


def sprawdz_url(url):
    """Sprawdza dostępność URL i zwraca wynik"""
    try:
        response = requests.get(url, timeout=5)
        status = response.status_code

        if status == 200:
            return f"✅ {url} działa (Status: {status})"
        elif status == 404:
            return f"⚠️ {url} nie znaleziono (Status: {status})"
        else:
            return f"ℹ️ {url} odpowiedział (Status: {status})"

    except requests.exceptions.ConnectionError:
        return f"❌ {url} - brak połączenia"
    except requests.exceptions.Timeout:
        return f"⏳ {url} - przekroczono czas oczekiwania"
    except requests.exceptions.RequestException as e:
        return f"❌ {url} - błąd: {e}"


def zapisz_do_pliku(wyniki):
    """Zapisuje wyniki do pliku"""
    nazwa = "wyniki.txt"
    with open(nazwa, "a", encoding="utf-8") as plik:
        plik.write(f"\n=== {datetime.now()} ===\n")
        for wynik in wyniki:
            plik.write(wynik + "\n")


def menu():
    print("\n=== URL CHECKER ===")
    print("1. Sprawdź jeden URL")
    print("2. Sprawdź wiele URL")
    print("3. Wyjście")


def main():
    while True:
        menu()
        wybor = input("Wybierz opcję: ")

        if wybor == "1":
            url = input("Podaj URL: ")

            if not sprawdz_format_url(url):
                print("❌ Niepoprawny format URL (dodaj http:// lub https://)")
                continue

            wynik = sprawdz_url(url)
            print(wynik)

        elif wybor == "2":
            urls = input("Podaj URL-e oddzielone przecinkami: ").split(",")

            wyniki = []

            for url in urls:
                url = url.strip()

                if not sprawdz_format_url(url):
                    wynik = f"❌ {url} - zły format"
                else:
                    wynik = sprawdz_url(url)

                print(wynik)
                wyniki.append(wynik)

            zapisz = input("Zapisać wyniki do pliku? (t/n): ").lower()
            if zapisz == "t":
                zapisz_do_pliku(wyniki)
                print("💾 Zapisano do pliku wyniki.txt")

        elif wybor == "3":
            print("👋 Koniec programu")
            break

        else:
            print("❌ Niepoprawna opcja")


if __name__ == "__main__":
    main()