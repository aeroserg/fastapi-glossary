from datetime import datetime
from typing import Dict, List
from fastapi import HTTPException, status
from .schemas import Term, TermCreate, TermUpdate


class GlossaryStorage:
    def __init__(self) -> None:
        self._terms: Dict[str, Term] = {}
        self._sequence = 1

    def list_terms(self) -> List[Term]:
        return sorted(self._terms.values(), key=lambda item: item.keyword)

    def get_term(self, keyword: str) -> Term:
        term = self._terms.get(keyword)
        if not term:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Term not found")
        return term

    def create_term(self, data: TermCreate) -> Term:
        if data.keyword in self._terms:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Keyword already exists")
        term = Term(id=self._sequence, keyword=data.keyword, description=data.description, created_at=datetime.utcnow())
        self._sequence += 1
        self._terms[term.keyword] = term
        return term

    def update_term(self, keyword: str, data: TermUpdate) -> Term:
        term = self.get_term(keyword)
        new_keyword = data.keyword if data.keyword is not None else term.keyword
        if new_keyword != keyword and new_keyword in self._terms:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Keyword already exists")
        description = data.description if data.description is not None else term.description
        updated = Term(id=term.id, keyword=new_keyword, description=description, created_at=term.created_at)
        if new_keyword != keyword:
            del self._terms[keyword]
        self._terms[new_keyword] = updated
        return updated

    def delete_term(self, keyword: str) -> None:
        term = self.get_term(keyword)
        del self._terms[term.keyword]
