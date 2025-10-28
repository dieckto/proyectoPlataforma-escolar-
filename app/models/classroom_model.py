from sqlalchemy import Column, Integer, String, Text, Boolean
from sqlalchemy.orm import relationship
from app.config.database import Base

class Classroom(Base):
    __tablename__ = 'classrooms'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    code = Column(String(10), unique=True, nullable=False)
    name = Column(String(50), nullable=False)
    building = Column(String(50))
    capacity = Column(Integer, nullable=False)
    has_projector = Column(Boolean, default=False)
    has_computers = Column(Boolean, default=False)
    description = Column(Text)
    
    # Relaciones
    groups = relationship("Group", back_populates="classroom")
    
    def __repr__(self):
        return f"<Classroom(id={self.id}, code='{self.code}')>"