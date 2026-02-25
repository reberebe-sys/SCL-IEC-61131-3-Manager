from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime, timezone
import scl_parser

# Database Configuration
SQLALCHEMY_DATABASE_URL = "sqlite:///./scl_manager.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database Model
class SCLProgram(Base):
    __tablename__ = "programs"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    code = Column(Text)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))

Base.metadata.create_all(bind=engine)

app = FastAPI(title="SCL IEC 61131-3 Manager")

# Dependency for DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic Schemas
class SCLCode(BaseModel):
    code: str

class SCLSaveRequest(BaseModel):
    name: str
    description: Optional[str] = ""
    code: str

class SCLProgramResponse(SCLSaveRequest):
    id: int
    created_at: datetime
    class Config:
        from_attributes = True

class ValidationResult(BaseModel):
    is_valid: bool
    errors: List[str]

class GenerationRequest(BaseModel):
    block_type: str # FB, FC, OB
    name: str
    inputs: List[dict]
    outputs: List[dict]
    description: Optional[str] = ""

@app.get("/")
async def root():
    return {"message": "SCL IEC 61131-3 API Running with SQLite DB"}

@app.post("/validate", response_model=ValidationResult)
async def validate_code(data: SCLCode):
    result = scl_parser.validate_scl(data.code)
    return result

@app.post("/generate")
async def generate_code(req: GenerationRequest):
    # Basic standard header for Siemens SCL
    code = f"FUNCTION_BLOCK \"{req.name}\"\n"
    code += "TITLE = " + (req.description if req.description else req.name) + "\n"
    code += "VERSION : 0.1\n\n"
    
    code += "VAR_INPUT\n"
    for inp in req.inputs:
        code += f"    {inp.get('name')} : {inp.get('type')}; // {inp.get('comment', '')}\n"
    code += "END_VAR\n\n"
    
    code += "VAR_OUTPUT\n"
    for outp in req.outputs:
        code += f"    {outp.get('name')} : {outp.get('type')}; // {outp.get('comment', '')}\n"
    code += "END_VAR\n\n"
    
    code += "BEGIN\n"
    code += "    // TODO: Implement logic here\n"
    code += "    \n"
    code += "END_FUNCTION_BLOCK\n"
    
    return {"code": code}

# DB CRUD Endpoints
@app.post("/programs", response_model=SCLProgramResponse)
def save_program(req: SCLSaveRequest, db: Session = Depends(get_db)):
    db_program = SCLProgram(name=req.name, description=req.description, code=req.code)
    db.add(db_program)
    db.commit()
    db.refresh(db_program)
    return db_program

@app.get("/programs", response_model=List[SCLProgramResponse])
def list_programs(db: Session = Depends(get_db)):
    return db.query(SCLProgram).all()

@app.get("/programs/{program_id}", response_model=SCLProgramResponse)
def get_program(program_id: int, db: Session = Depends(get_db)):
    program = db.query(SCLProgram).filter(SCLProgram.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    return program

@app.delete("/programs/{program_id}")
def delete_program(program_id: int, db: Session = Depends(get_db)):
    program = db.query(SCLProgram).filter(SCLProgram.id == program_id).first()
    if not program:
        raise HTTPException(status_code=404, detail="Program not found")
    db.delete(program)
    db.commit()
    return {"message": "Program deleted successfully"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
