from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.config.database import Base

class Teacher(Base):
    __tablename__ = 'teachers'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    teacher_code = Column(String(20), unique=True, nullable=False)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    specialization = Column(String(100))
    phone = Column(String(15))
    email = Column(String(100))
    
    # Relaciones
    user = relationship("User", backref="teacher_profile")
    groups = relationship("Group", back_populates="teacher")
    
    def __repr__(self):
        return f"<Teacher(id={self.id}, code='{self.teacher_code}')>"