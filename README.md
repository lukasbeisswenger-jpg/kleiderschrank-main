# Kleiderschrank

Der digitale Kleiderschrank, indem man seine Klamotten sauber und ordentlich innerhalb eines Web-Interfaces verwalten kann.

## Setup

```powershell
cd kleiderschrank
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Der Code ist nur in Google Chrome getestet.

## Starten

```powershell
uvicorn app.main:app --reload
```

Die Dokumentation steht unter <http://127.0.0.1:8000/docs> bereit.