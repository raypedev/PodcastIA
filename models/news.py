from pydantic import BaseModel


class News(BaseModel):

    title: str
    source: str
    link: str
    published: str
    summary: str
    score: int = 0