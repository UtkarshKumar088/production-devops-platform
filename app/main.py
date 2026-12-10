from fastapi import FastAPI,Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.database import engine, Base,SessionLocal
from app import models
from app import schemas


app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()




notes=[]
next_id = 1

@app.get("/home")

def home():
	return{"message": "Welcome to DevOps API"}

#@app.post("/notes")
#
#def create_note(note:NoteCreate):
#	global next_id
#
#	new_note=Note(
#		id=next_id,
#		title=note.title,
#		content=note.content
#	)
#	notes.append(new_note)
#	next_id+=1
#	
#	return{"message":"Here is the note",
#		"note":new_note
##
##}

@app.post("/notes")
def create_note(note: schemas.NoteCreate, db: Session = Depends(get_db)):

    new_note = models.Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return {
        "message": "Note created successfully",
        "note": {
            "id": new_note.id,
            "title": new_note.title,
            "content": new_note.content
        }
    }

#@app.get("/notes")
#
#def get_notes():
#	return notes

@app.get("/notes")
def get_notes(db: Session = Depends(get_db)):
    notes = db.query(models.Note).all()
    return notes


#@app.put("/notes/{id}")
#def edit_notes(id: int, updated_note:NoteCreate):
#	for note in notes:
#		if note.id==id:
#			note.title=updated_note.title
#			note.content=updated_note.content
#
#			return{"message":"Note updated",
#				"Note":note	}
#	raise HTTPException(
#		status_code=404,
#		detail="Note not found"
#)
#		
#


@app.put("/notes/{id}")
def edit_notes(
    id: int,
    updated_note: schemas.NoteCreate,
    db: Session = Depends(get_db)
):
    # Step 1: Database mein note search karo
    note = db.query(models.Note).filter(models.Note.id == id).first()

    # Step 2: Agar note nahi mila
    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    # Step 3: Note ki values update karo
    note.title = updated_note.title
    note.content = updated_note.content

    # Step 4: Changes database mein save karo
    db.commit()
    db.refresh(note)

    # Step 5: Response return karo
    return {
        "message": "Note updated successfully",
        "note": {
            "id": note.id,
            "title": note.title,
            "content": note.content
        }
    }


#
#@app.delete("/notes/{id}")
#def deleted_note(id:int):
#	for note in notes:
#		if note.id==id:
#			notes.remove(note)
#			return{"Message":"deleted",
#				"note": note	}
#					
#	raise HTTPException(
#		status_code=404,
#		detail="Note not found"
#		
#
#
#	)

@app.delete("/notes/{id}")
def deleted_note(
    id: int,
    db: Session = Depends(get_db)
):
    # Step 1: Database mein note search karo
    note = db.query(models.Note).filter(models.Note.id == id).first()

    # Step 2: Agar note nahi mila
    if note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    # Step 3: Delete karne se pehle note ki details save karo
    deleted_data = {
        "id": note.id,
        "title": note.title,
        "content": note.content
    }

    # Step 4: Database se note delete karo
    db.delete(note)
    db.commit()

    # Step 5: Response return karo
    return {
        "message": "Note deleted successfully",
        "note": deleted_data
    }
