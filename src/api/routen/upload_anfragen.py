"""Route POST /jobs: Upload eines Dokuments anfragen.

Ablauf im fertigen System:
  1. Der Client ruft POST /jobs auf.
  2. Es wird eine neue Job-ID erzeugt und der Job in DynamoDB angelegt
     (Status "wartet_auf_upload").
  3. Mit boto3 wird eine Presigned URL erzeugt.
  4. Der Client bekommt Job-ID und Presigned URL zurück und lädt sein Dokument
     damit direkt in AWS S3 hoch. Die Datei läuft dabei NICHT über diese Route.

Derzeit ist die Route nur angelegt und antwortet mit 501 "Noch nicht umgesetzt".
"""

from fastapi import APIRouter, HTTPException   # APIRouter = Sammlung von Routen, HTTPException = Fehlerantwort

from api.modelle import UploadAnfrageAntwort    # Vorlage für die Antwort dieser Route

# Der Router fasst die Route zusammen, damit main.py sie einbinden kann.
# tags=["Jobs"]: in Swagger erscheint die Route unter der Überschrift "Jobs".
router = APIRouter(tags=["Jobs"])


@router.post(
    "/jobs",                                  # Pfad der Route
    response_model=UploadAnfrageAntwort,      # die Antwort muss dieser Vorlage entsprechen
    status_code=201,                          # 201 = "Created": bei Erfolg wurde etwas Neues angelegt
    summary="Upload anfragen",                # Kurzbeschreibung in der Swagger-Übersicht
    description="Legt einen neuen Job an und liefert eine Presigned URL, "
                "mit der das Dokument direkt in S3 hochgeladen wird.",   # ausführliche Erklärung in Swagger
)
def upload_anfragen():
    # TODO: Job-ID erzeugen, Job in DynamoDB anlegen, Presigned URL mit boto3 erzeugen
    # 501 = "Not Implemented": die Route existiert, ist aber noch nicht fertig
    raise HTTPException(status_code=501, detail="Noch nicht umgesetzt")