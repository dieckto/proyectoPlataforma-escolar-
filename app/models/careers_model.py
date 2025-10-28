from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship
from app.config.database import Base

class Career(Base):
    __tablename__ = 'careers'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(10), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    duration_semesters = Column(Integer, nullable=False)
    
    # Relaciones
    subjects = relationship("Subject", back_populates="career")
    
    def __repr__(self):
        return f"<Career(id={self.id}, name='{self.name}')>"