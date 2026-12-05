# Konsultacje Psychologiczne - System Rezerwacji

Projekt zaliczeniowy z przedmiotu Projektowanie aplikacji webowych (SWPS) -
system rezerwacji konsultacji psychologicznych.

## Uruchomienie

```powershell
# utworzenie i aktywacja wirtualnego srodowiska
python -m venv .venv
.venv\Scripts\Activate.ps1

# instalacja zaleznosci
pip install -r requirements.txt

# migracje bazy danych
python manage.py migrate

# uruchomienie serwera developerskiego
python manage.py runserver
```

Aplikacja bedzie dostepna pod adresem http://127.0.0.1:8000/, a panel administracyjny
pod http://127.0.0.1:8000/admin/ (wymaga wlasnego superusera: `python manage.py createsuperuser`).

## Planowane funkcje

- Rejestracja i logowanie uzytkownikow
- Przegladanie listy specjalistow wedlug specjalizacji
- Rezerwacja terminu konsultacji online/stacjonarnie/hybrydowo
- Panel administracyjny do zarzadzania specjalistami i terminami

## Technologie

- Python 3.13
- Django 6
- SQLite
- Git / GitHub (kontrola wersji)
- VS Code
