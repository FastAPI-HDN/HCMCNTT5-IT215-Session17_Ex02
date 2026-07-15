from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import engine, Base, get_db
import services

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hospital EHR System API")

@app.post("/initialize")
def initialize_system(db: Session = Depends(get_db)):
    return services.init_mock_data(db)

@app.get("/doctors")
def read_doctors_report(db: Session = Depends(get_db)):
    doctors = services.get_doctors_and_patients(db)
    return [
        {
            "id": doc.id,
            "doctor_name": doc.name,
            "specialty": doc.specialty,
            "managed_patients": [
                {
                    "id": pat.id,
                    "code": pat.patient_code,
                    "insurance_details": {
                        "number": pat.insurance.insurance_number,
                        "expiry": pat.insurance.expiry_date.isoformat()
                    } if pat.insurance else None,
                    "prescribed_medications": [
                        {
                            "id": med.id,
                            "name": med.name
                        } for med in pat.medications
                    ]
                } for pat in doc.patients
            ]
        } for doc in doctors
    ]

@app.delete("/patients/{patient_id}")
def purge_patient(patient_id: int, db: Session = Depends(get_db)):
    success = services.delete_patient_record(db, patient_id)
    if not success:
        raise HTTPException(status_code=404, detail="Patient file not found")
    return {"status": "success", "message": f"Patient {patient_id} and associated Insurance data successfully cleaned up"}