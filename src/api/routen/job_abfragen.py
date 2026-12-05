"""Route GET /jobs/{job_id}: Status und Ergebnis eines Jobs abfragen.

Die Verarbeitung eines Dokuments dauert 30 Sekunden oder länger. Deshalb bekommt
der Client bei POST /jobs noch kein Ergebnis, sondern nur eine Job-ID.
Mit dieser Route fragt er später nach, ob sein Ergebnis fertig ist.

Ablauf im fertigen System:
  1. Der Client ruft z. B. GET /jobs/abc123 auf.
  2. Status und Ergebnis werden aus DynamoDB gelesen.
  3. Die Antwort wird im Format JobStatus zurückgegeben
     (bei Status "fertig" mit dem extrahierten JSON im Feld "ergebnis").

Derzeit ist die Route nur angelegt und antwortet mit 501 "Noch nicht umgesetzt".
"""

from fastapi import APIRouter, HTTPException

from api.modelle import JobStatus    # Vorlage für die Antwort dieser Route

router = APIRouter(tags=["Jobs"])


@router.get(
    "/jobs/{job_id}",        # {job_id} ist ein Platzhalter: GET /jobs/abc123 -> job_id = "abc123"
    response_model=JobStatus,
    summary="Status und Ergebnis abfragen",
    description="Liefert den Status eines Jobs und nach Abschluss die extrahierten Daten als JSON.",
)
def job_abfragen(job_id: str):
    # job_id wird von FastAPI automatisch aus der Adresse gelesen und hier übergeben
    # TODO: Status und Ergebnis aus DynamoDB lesen
    raise HTTPException(status_code=501, detail="Noch nicht umgesetzt")