from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database import Base

class Student(Base):
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    career_id = Column(Integer, ForeignKey('careers.id'), nullable=False)
    student_code = Column(String(20), unique=True, nullable=False)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    birth_date = Column(Date)
    phone = Column(String(15))
    address = Column(String(200))
    
    # Relaciones
    user = relationship("User", backref="student_profile")
    career = relationship("Career", backref="students")
    enrollments = relationship("Enrollment", back_populates="student")
    class_schedules = relationship("ClassSchedule", back_populates="student")
    
    def __repr__(self):
        return f"<Student(id={self.id}, code='{self.student_code}')>"