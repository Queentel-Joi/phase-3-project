from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class County(Base):
    __tablename__ = "counties"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

    services = relationship("Service", back_populates="county")

    def list_services(self):
        """Return all services in this county as list of dicts"""
        return [{"name": s.name, "description": s.description} for s in self.services]


class Service(Base):
    __tablename__ = "services"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String)
    county_id = Column(Integer, ForeignKey("counties.id"))

    county = relationship("County", back_populates="services")
    contacts = relationship("ContactInfo", back_populates="service")

    def get_contacts(self):
        """Return contacts as list of dicts"""
        return [
            {
                "office": c.office_location,
                "phone": c.phone_number,
                "email": c.email
            }
            for c in self.contacts
        ]


class ContactInfo(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True)
    office_location = Column(String, nullable=False)
    phone_number = Column(String, nullable=False)
    email = Column(String, nullable=False)
    service_id = Column(Integer, ForeignKey("services.id"))

    service = relationship("Service", back_populates="contacts")
