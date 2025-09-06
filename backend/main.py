from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from datetime import datetime
import os

# SQLAdmin imports
from sqladmin import Admin, ModelView

# Database setup
DATABASE_URL = "sqlite:///./ai2prod.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database Models
class Contact(Base):
    __tablename__ = "contacts"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    subject = Column(String)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

class GetStartedRequest(Base):
    __tablename__ = "get_started_requests"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    company = Column(String)
    phone = Column(String)
    project_type = Column(String)
    budget = Column(String)
    timeline = Column(String)
    description = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

# Create tables
Base.metadata.create_all(bind=engine)

# Pydantic Models
class ContactCreate(BaseModel):
    name: str
    email: str
    subject: str = ""
    message: str

class GetStartedCreate(BaseModel):
    name: str
    email: str
    company: str = ""
    phone: str = ""
    project_type: str = ""
    budget: str = ""
    timeline: str = ""
    description: str

class ContactResponse(BaseModel):
    id: int
    name: str
    email: str
    subject: str
    message: str
    created_at: datetime

class GetStartedResponse(BaseModel):
    id: int
    name: str
    email: str
    company: str
    phone: str
    project_type: str
    budget: str
    timeline: str
    description: str
    created_at: datetime

# FastAPI app
app = FastAPI(title="AI2Prod API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# SQLAdmin setup
admin = Admin(app, engine)

# Admin views
class ContactAdmin(ModelView, model=Contact):
    column_list = [Contact.id, Contact.name, Contact.email, Contact.subject, Contact.created_at]
    column_searchable_list = [Contact.name, Contact.email, Contact.subject]
    column_sortable_list = [Contact.id, Contact.name, Contact.email, Contact.created_at]
    column_default_sort = [(Contact.created_at, True)]
    name = "Contact"
    name_plural = "Contacts"

class GetStartedAdmin(ModelView, model=GetStartedRequest):
    column_list = [GetStartedRequest.id, GetStartedRequest.name, GetStartedRequest.email, 
                   GetStartedRequest.company, GetStartedRequest.project_type, GetStartedRequest.created_at]
    column_searchable_list = [GetStartedRequest.name, GetStartedRequest.email, GetStartedRequest.company]
    column_sortable_list = [GetStartedRequest.id, GetStartedRequest.name, GetStartedRequest.email, GetStartedRequest.created_at]
    column_default_sort = [(GetStartedRequest.created_at, True)]
    name = "Get Started Request"
    name_plural = "Get Started Requests"

admin.add_view(ContactAdmin)
admin.add_view(GetStartedAdmin)

# Dependency to get database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# API Routes
@app.post("/api/contact")
async def create_contact(contact: ContactCreate, db: Session = Depends(get_db)):
    """Create a new contact message"""
    db_contact = Contact(**contact.dict())
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return {"message": "Contact message submitted successfully"}

@app.post("/api/get-started")
async def create_get_started_request(request: GetStartedCreate, db: Session = Depends(get_db)):
    """Create a new get started request"""
    db_request = GetStartedRequest(**request.dict())
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return {"message": "Get started request submitted successfully"}

@app.get("/api/admin/contacts")
async def get_contacts(db: Session = Depends(get_db)):
    """Get all contact messages for admin"""
    contacts = db.query(Contact).order_by(Contact.created_at.desc()).all()
    return contacts

@app.get("/api/admin/get-started")
async def get_started_requests(db: Session = Depends(get_db)):
    """Get all get started requests for admin"""
    requests = db.query(GetStartedRequest).order_by(GetStartedRequest.created_at.desc()).all()
    return requests

@app.delete("/api/admin/contacts/{contact_id}")
async def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    """Delete a contact message"""
    contact = db.query(Contact).filter(Contact.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact not found")
    
    db.delete(contact)
    db.commit()
    return {"message": "Contact deleted successfully"}

@app.delete("/api/admin/get-started/{request_id}")
async def delete_get_started_request(request_id: int, db: Session = Depends(get_db)):
    """Delete a get started request"""
    request = db.query(GetStartedRequest).filter(GetStartedRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    
    db.delete(request)
    db.commit()
    return {"message": "Request deleted successfully"}

@app.get("/")
async def root():
    return {"message": "AI2Prod API is running", "admin_url": "/admin"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)