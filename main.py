from fastapi import FastAPI, Request, Form
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="Estimateur Mutuelle Santé")

# IMPORTANT : autoriser toutes les origines (nécessaire pour le développement et les tests)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir les fichiers statiques (html, css, js) depuis le dossier courant
app.mount("/", StaticFiles(directory=".", html=True), name="static")


@app.post("/calculer")
async def calculer_mutuelle(
    nom: str = Form(...),
    prenom: str = Form(...),
    age: int = Form(...),
    antecedents_graves: bool = Form(False),
    sport_risque: bool = Form(False),
    fumeur: bool = Form(False),
):
    # Préparation de la liste des réponses "Oui"/"Non"
    reponses_questionnaire = []
    if antecedents_graves:
        reponses_questionnaire.append("Oui")
    else:
        reponses_questionnaire.append("Non")
    
    if sport_risque:
        reponses_questionnaire.append("Oui")
    else:
        reponses_questionnaire.append("Non")
    
    if fumeur:
        reponses_questionnaire.append("Oui")
    else:
        reponses_questionnaire.append("Non")

    # Calcul EXACTEMENT comme demandé
    cout_base = 50
    cout_questions = reponses_questionnaire.count("Oui") * 10
    surcharge_age = 0
    if isinstance(age, int) and age > 65:
        surcharge_age = 0.02 * (age - 65) * cout_base
    
    cout_total = round(cout_base + cout_questions + surcharge_age, 2)

    return JSONResponse({
        "nom": nom,
        "prenom": prenom,
        "age": age,
        "mensualite": cout_total,
        "detail": f"{cout_base} € base + {cout_questions} € questions + {surcharge_age:.2f} € âge"
    })


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=813, reload=False)