# Kleiderschrank

Digitaler Kleiderschrank zum Verwalten deiner Kleidungsstücke mit FastAPI, SQLite und einer Outfit-Wetterempfehlung.

## Setup

```powershell
cd kleiderschrank
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Starten

```powershell
uvicorn app.main:app --reload
```

Danach steht die Dokumentation unter <http://127.0.0.1:8000/docs> bereit.

## Features

- CRUD-API für Kleidungsstücke (`/items`)
- Authentifizierung via JWT (`/auth/register`, `/auth/token`), Demo-User `demo/demo123`
- Wetterbasierte Outfit-Empfehlung mit Fallback (`/external/outfit`)
- Einfache HTML-Übersicht unter `/`

## Tests (manuell)

```powershell
# Token holen
$token = (Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/auth/token -Body @{username='demo';password='demo123'})
$headers = @{ Authorization = "Bearer $($token.access_token)" }

# Kleidungsstück anlegen
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/items -Headers $headers -Body '{"name":"Mantel","category":"Winter","color":"blau"}' -ContentType 'application/json'
```
