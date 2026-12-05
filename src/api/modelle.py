"""Aufbau der Antworten der REST-Schnittstelle.

Jede Klasse hier ist eine "Vorlage" für eine Antwort: Sie legt fest, welche Felder
eine Antwort hat und welchen Typ diese Felder haben.

Wofür das gut ist:
  - FastAPI prüft jede Antwort automatisch gegen diese Vorlage
    (fehlt ein Feld oder hat es den falschen Typ, gibt es sofort einen Fehler).
  - Swagger zeigt die Vorlagen unten unter "Schemas" an, damit jeder sieht,
    was die Schnittstelle zurückgibt.

Unterschied zu schema.py:
  - schema.py   -> was das KI-Modell liefern muss (Diagnosen, Laborwerte ...)
  - modelle.py  -> was unsere Schnittstelle an den Client zurückgibt
                   (das Ergebnis aus schema.py steckt dort im Feld "ergebnis")
"""

from datetime import datetime      # für Datum und Uhrzeit (Ablaufzeit des Upload-Links)
from typing import Literal         # erlaubt nur bestimmte, fest vorgegebene Werte

from pydantic import BaseModel, Field   # BaseModel = Grundlage jeder Vorlage, Field = Zusatzinfos zu einem Feld

from schema import Extraktion      # das Ergebnis der Analyse (aus schema.py)


class UploadAnfrageAntwort(BaseModel):
    """Antwort auf POST /jobs.

    Der Client bekommt eine Job-ID und einen zeitlich begrenzten Link (Presigned URL),
    mit dem er sein Dokument direkt in AWS S3 hochladen kann.
    """

    # description = Erklärung des Feldes; sie wird nur in Swagger angezeigt
    # und hat keinen Einfluss darauf, wie das Programm funktioniert.
    job_id: str = Field(description="Eindeutige Kennung des Auftrags")
    upload_url: str = Field(description="Adresse, an die das Dokument hochgeladen wird (Presigned URL)")
    upload_felder: dict = Field(description="Zusätzliche Felder, die beim Upload mitgeschickt werden müssen")
    gueltig_bis: datetime = Field(description="Zeitpunkt, bis zu dem der Upload-Link gültig ist")


class JobStatus(BaseModel):
    """Antwort auf GET /jobs/{job_id}.

    Zeigt, wie weit die Verarbeitung eines Auftrags ist, und enthält
    nach Abschluss das extrahierte Ergebnis.
    """

    job_id: str = Field(description="Eindeutige Kennung des Auftrags")

    # Literal: der Status darf NUR einer dieser vier Werte sein
    #   wartet_auf_upload -> Job angelegt, Dokument noch nicht in S3
    #   in_verarbeitung   -> Dokument ist da, Analyse läuft
    #   fertig            -> Ergebnis liegt vor
    #   fehlgeschlagen    -> bei der Verarbeitung ist ein Fehler aufgetreten
    status: Literal["wartet_auf_upload", "in_verarbeitung", "fertig", "fehlgeschlagen"] = Field(
        description="Aktueller Stand der Verarbeitung"
    )

    # "Extraktion | None" heißt: entweder ein Ergebnis oder nichts (None).
    # default=None: solange der Job nicht fertig ist, bleibt das Feld leer.
    ergebnis: Extraktion | None = Field(
        default=None, description="Extrahierte Daten, sobald der Status 'fertig' ist"
    )
    fehlermeldung: str | None = Field(
        default=None, description="Grund des Fehlers, falls der Status 'fehlgeschlagen' ist"
    )
