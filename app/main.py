from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException


app = FastAPI()

class Note(BaseModel):
	id: int
	title: str
	content: str

class NoteCreate(BaseModel):
	title: str
	content: str


notes=[]
next_id = 1

@app.get("/home")

def home():
	return{"message": "Welcome to DevOps API"}

@app.post("/notes")

def create_note(note:NoteCreate):
	global next_id

	new_note=Note(
		id=next_id,
		title=note.title,
		content=note.content
	)
	notes.append(new_note)
	next_id+=1
	
	return{"message":"Here is the note",
		"note":new_note

}

@app.get("/notes")

def get_notes():
	return notes



@app.put("/notes/{id}")
def edit_notes(id: int, updated_note:NoteCreate):
	for note in notes:
		if note.id==id:
			note.title=updated_note.title
			note.content=updated_note.content

			return{"message":"Note updated",
				"Note":note	}
	raise HTTPException(
		status_code=404,
		detail="Note not found"
)
		



@app.delete("/notes/{id}")
def deleted_note(id:int):
	for note in notes:
		if note.id==id:
			notes.remove(note)
			return{"Message":"deleted",
				"note": note	}
					
	raise HTTPException(
		status_code=404,
		detail="Note not found"
		


	)

