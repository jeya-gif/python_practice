from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_

from database import SessionLocal
from models import Article

app = FastAPI()


# Dependency: Create new DB session for every request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Get All Articles (Always Fresh Data)
@app.get("/articles")
def get_all_articles(db: Session = Depends(get_db)):
    return db.query(Article).all()


# Search Articles
@app.get("/search")
def search_articles(query: str, db: Session = Depends(get_db)):
    results = db.query(Article).filter(
        or_(
            Article.title.ilike(f"%{query}%"),
            Article.content.ilike(f"%{query}%")
        )
    ).all()

    return results


# Update Article
@app.put("/articles/{article_id}")
def update_article(article_id: int, title: str, content: str, db: Session = Depends(get_db)):

    article = db.query(Article).filter(Article.id == article_id).first()

    if not article:
        raise HTTPException(status_code=404, detail="Article not found")

    # Update values
    article.title = title
    article.content = content

    db.commit()          # Save changes to SQL Server
    db.refresh(article)  # Reload updated row from DB

    return {
        "message": "Article updated successfully",
        "updated_article": article
    }
