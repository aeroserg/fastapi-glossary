from typing import List
import argparse
import os

import uvicorn
from fastapi import FastAPI, status
from .schemas import Term, TermCreate, TermUpdate
from .storage import GlossaryStorage


app = FastAPI(title="FastAPI Glossary", version="1.0.0")
storage = GlossaryStorage()


@app.get("/terms", response_model=List[Term], summary="Получить все термины")
def read_terms() -> List[Term]:
    return storage.list_terms()


@app.get("/terms/{keyword}", response_model=Term, summary="Получить термин по ключу")
def read_term(keyword: str) -> Term:
    return storage.get_term(keyword)


@app.post("/terms", response_model=Term, status_code=status.HTTP_201_CREATED, summary="Добавить новый термин")
def create_new_term(data: TermCreate) -> Term:
    return storage.create_term(data)


@app.put("/terms/{keyword}", response_model=Term, summary="Обновить термин")
def update_existing_term(keyword: str, data: TermUpdate) -> Term:
    return storage.update_term(keyword, data)


@app.delete("/terms/{keyword}", status_code=status.HTTP_204_NO_CONTENT, summary="Удалить термин")
def remove_term(keyword: str) -> None:
    storage.delete_term(keyword)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run FastAPI glossary locally")
    parser.add_argument("--host", default=os.getenv("HOST", "127.0.0.1"))
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.getenv("PORT", "8010")),
        help="Port to bind the HTTP server",
    )
    parser.add_argument(
        "--reload",
        action="store_true",
        default=bool(os.getenv("RELOAD", "")),
        help="Enable autoreload (useful for local dev)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    uvicorn.run("app.main:app", host=args.host, port=args.port, reload=args.reload)


if __name__ == "__main__":
    main()
