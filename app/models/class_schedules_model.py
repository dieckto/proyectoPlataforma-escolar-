from sqlalchemy import Column, Integer, ForeignKey, Date, Time, Boolean, Text
from sqlalchemy.orm import relationship
from app.config.database import Base

class ClassSchedule(Base):
    __tablename__ = 'class_schedules'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False)
    group_id = Column(Integer, ForeignKey('groups.id'), nullable=False)
    class_date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)
    is_attended = Column(Boolean, default=False)
    notes = Column(Text)
    
    # Relaciones
    student = relationship("Student", back_populates="class_schedules")
    group = relationship("Group")
    
    def __repr__(self):
        return f"<ClassSchedule(id={self.id}, student_id={self.student_id}, date={self.class_date})>"