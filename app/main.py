from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import sys
from pathlib import Path

# Add Backend directory to path to import routes
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))
from routes.calculator_routes import router as calc_router
from routes.history_routes import router as history_router


app = FastAPI(title="Calculator API")


# CORS (allow frontend to connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# include routers
app.include_router(calc_router)
app.include_router(history_router)


@app.get("/")
def root():
    return {"status": "Calculator API running"}