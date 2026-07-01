from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import cv_data

app = FastAPI(
    title="Cesar Rodriguez — CV API",
    description="Personal REST API exposing CV, skills and integration experience.",
    version="1.0.0",
    docs_url=None,
    redoc_url=None,
    openapi_url=None
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/cv")
def get_cv():
    return {
        "contact": cv_data.contact,
        "skills": cv_data.skills,
        "experience": cv_data.experience,
    }


@app.get("/cv/contact")
def get_contact():
    return cv_data.contact


@app.get("/cv/skills")
def get_skills():
    return cv_data.skills


@app.get("/cv/experience")
def get_experience():
    return cv_data.experience
