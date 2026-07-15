from datetime import date
from sqlalchemy.orm import Session
from models import Doctor, Patient, Insurance, Medication

def init_mock_data(db: Session):
    doc_1 = Doctor(name="Dr. Nguyen Van A", specialty="Cardiology")
    doc_2 = Doctor(name="Dr. Tran Thi B", specialty="Pediatrics")
    db.add_all([doc_1, doc_2])
    db.commit()

    med_1 = Medication(name="Paracetamol")
    med_2 = Medication(name="Amoxicillin")
    med_3 = Medication(name="Ibuprofen")
    db.add_all([med_1, med_2, med_3])
    db.commit()

    pat_1 = Patient(patient_code="PAT-001", doctor_id=doc_1.id)
    pat_2 = Patient(patient_code="PAT-002", doctor_id=doc_1.id)
    pat_3 = Patient(patient_code="PAT-003", doctor_id=doc_2.id)
    db.add_all([pat_1, pat_2, pat_3])
    db.commit()

    ins_1 = Insurance(insurance_number="INS-99901", expiry_date=date(2028, 12, 31), patient_id=pat_1.id)
    ins_2 = Insurance(insurance_number="INS-99902", expiry_date=date(2027, 6, 30), patient_id=pat_2.id)
    ins_3 = Insurance(insurance_number="INS-99903", expiry_date=date(2029, 1, 15), patient_id=pat_3.id)
    db.add_all([ins_1, ins_2, ins_3])

    pat_1.medications.append(med_1)
    pat_1.medications.append(med_2)
    pat_2.medications.append(med_2)
    pat_2.medications.append(med_3)
    pat_3.medications.append(med_1)

    db.commit()
    return {"status": "success", "message": "Database successfully initialized with 3NF structures"}

def get_doctors_and_patients(db: Session):
    return db.query(Doctor).all()

def delete_patient_record(db: Session, patient_id: int):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if patient:
        db.delete(patient)
        db.commit()
        return True
    return False