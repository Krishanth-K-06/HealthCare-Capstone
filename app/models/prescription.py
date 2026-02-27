from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class Prescription(Base):
    __tablename__ = "prescriptions"

    id = Column(Integer, primary_key=True, index=True)

    appointment_id = Column(
        Integer,
        ForeignKey("appointments.id"),
        nullable=False,
        unique=True
    )

    notes = Column(String, nullable=True)

    medicines = Column(String, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    appointment = relationship(
        "Appointment",
        back_populates="prescription"
    )