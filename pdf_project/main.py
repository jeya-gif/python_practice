from fastapi import FastAPI
from routers.pdf_router import router as pdf_router

app = FastAPI(title="PDF Splitter")

app.include_router(pdf_router)
