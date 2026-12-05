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

# uruchomienie skryptu testowego
python hello.py
```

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
