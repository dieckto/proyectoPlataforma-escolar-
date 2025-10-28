from sqlalchemy import Column, Integer, ForeignKey, DateTime, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from app.config.database import Base 

class EnrollmentStatus(enum.Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    DROPPED = "dropped"

class Enrollment(Base):
    __tablename__ = 'enrollments'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    group_id = Column(Integer, ForeignKey('groups.id'), nullable=False)
    enrollment_date = Column(DateTime, default=func.now())
    status = Column(Enum(EnrollmentStatus), default=EnrollmentStatus.ACTIVE)
    
    # Relaciones
    student = relationship("Student", back_populates="enrollments")
    group = relationship("Group", back_populates="enrollments")
    
    def __repr__(self):
        return f"<Enrollment(id={self.id}, student_id={self.student_id}, group_id={self.group_id})>"