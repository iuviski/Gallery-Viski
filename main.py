import uvicorn
from fastapi import FastAPI, Depends, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Session

class Base(DeclarativeBase):
    pass

class Painting(Base):
    __tablename__ = "paintings"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    artist = Column(String)
    style = Column(String)
    image = Column(String)

SQLALCHEMY_DATABASE_URL = "sqlite:///./gallery.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="./templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/paintings")
def get_paintings(db: Session = Depends(get_db)):
    return db.query(Painting).all()

@app.post("/paintings")
def create_painting(
    title: str,
    artist: str,
    style: str,
    image: str,
    db: Session = Depends(get_db)
):
    painting = Painting(
        title=title,
        artist=artist,
        style=style,
        image=image
    )
    db.add(painting)
    db.commit()
    db.refresh(painting)
    return painting

@app.delete("/paintings/{painting_id}")
def delete_painting(painting_id: int, db: Session = Depends(get_db)):
    painting = db.query(Painting).filter(Painting.id == painting_id).first()

    if not painting:
        return {"error": "Painting not found"}

    db.delete(painting)
    db.commit()
    return {"message": "Deleted"}

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)

@app.put("/paintings/{painting_id}")
def update_painting(
    painting_id: int,
    title: str,
    artist: str,
    style: str,
    image: str,
    db: Session = Depends(get_db)
):
    painting = db.query(Painting).filter(Painting.id == painting_id).first()

    if not painting:
        return {"error": "Painting not found"}

    painting.title = title
    painting.artist = artist
    painting.style = style
    painting.image = image

    db.commit()
    db.refresh(painting)

    return painting