from fastapi import FastAPI
from intelli_ai.api.routes import health


def create_app() -> FastAPI:
    app = FastAPI(title="Intelli AI API", version="1.0.0")

    # Include health check routes
    app.include_router(health.router, prefix="/health", tags=["Health"])

    return app


app = create_app()
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("intelli_ai.api.app:app", host="0.0.0.0", port=8000, reload=True)
