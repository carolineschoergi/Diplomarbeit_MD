"""Route GET /jobs/{job_id}/markiertes-dokument: markiertes Dokument herunterladen.

Gehört zum Soll-Ziel "Markierung im Originaldokument": Die erkannten Informationen
werden im Original-PDF markiert, damit man sie schnell überprüfen kann.

Ablauf im fertigen System:
  1. Der Client ruft z. B. GET /jobs/abc123/markiertes-dokument auf.
  2. Das markierte PDF wird aus S3 geladen.
  3. Es wird als Datei zurückgegeben (kein JSON, deshalb gibt es hier kein response_model).

Derzeit ist die Route nur angelegt und antwortet mit 501 "Noch nicht umgesetzt".
"""

from fastapi import APIRouter, HTTPException

router = APIRouter(tags=["Jobs"])


@router.get(
    "/jobs/{job_id}/markiertes-dokument",
    summary="Markiertes Dokument herunterladen",
    description="Liefert das Originaldokument als PDF, in dem die erkannten Informationen markiert sind.",
)
def markiertes_dokument(job_id: str):
    # TODO: markiertes PDF aus S3 laden und als Datei zurückgeben
    raise HTTPException(status_code=501, detail="Noch nicht umgesetzt")