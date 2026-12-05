"""Startpunkt der REST-Schnittstelle.

Diese Datei erstellt die FastAPI-Anwendung und bindet alle Routen ein.
Gestartet wird sie im Projektordner mit:

    uvicorn api.main:app --reload --app-dir src

  - "api.main:app"   -> nimm das Objekt "app" aus der Datei api/main.py
  - "--reload"       -> Server startet bei jeder gespeicherten Änderung automatisch neu
  - "--app-dir src"  -> Python sucht die Module im Ordner src

Danach ist die Swagger-Dokumentation unter http://127.0.0.1:8000/docs erreichbar.
"""

from fastapi import FastAPI                      # das Framework für die REST-Schnittstelle
from fastapi.responses import RedirectResponse   # Antwort, die den Browser auf eine andere Adresse weiterleitet

# Jede Route liegt in einer eigenen Datei im Ordner api/routen
from api.routen import job_abfragen, markiertes_dokument, upload_anfragen

# Die Anwendung selbst. Titel, Version und Beschreibung erscheinen oben in Swagger.
app = FastAPI(
    title="Medizinische Datenextraktion",
    version="0.1.0",
    description="Automatisierte Erkennung und Kodierung medizinischer Informationen aus Befunddokumenten.",
)

# Die Routen aus den einzelnen Dateien an die Anwendung anhängen.
# Erst dadurch sind sie über HTTP erreichbar und erscheinen in Swagger.
app.include_router(upload_anfragen.router)       # POST /jobs
app.include_router(job_abfragen.router)          # GET  /jobs/{job_id}
app.include_router(markiertes_dokument.router)   # GET  /jobs/{job_id}/markiertes-dokument


# include_in_schema=False: diese Weiterleitung soll nicht als eigene Route in Swagger auftauchen
@app.get("/", include_in_schema=False)
def startseite():
    """Leitet die Startadresse (http://127.0.0.1:8000) direkt zur Swagger-Dokumentation weiter."""
    return RedirectResponse(url="/docs")