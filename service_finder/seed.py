from .database import get_session, Base, engine
from .models import County, Service, ContactInfo

def seed():

    Base.metadata.create_all(bind=engine)

    with next(get_session()) as session:

        nairobi = session.query(County).filter(County.name=="Nairobi").first()
        if not nairobi:
            nairobi = County(name="Nairobi")
            session.add(nairobi)
            session.commit()


        business_permit = session.query(Service).filter(Service.name=="Business Permit").first()
        if not business_permit:
            business_permit = Service(
                name="Business Permit",
                description="Application for business operating license",
                county=nairobi
            )
            session.add(business_permit)
            session.commit()

            contact = ContactInfo(
                office_location="City Hall, Nairobi",
                phone_number="0712-345-678",
                email="permits@nairobi.go.ke",
                service=business_permit
            )
            session.add(contact)
            session.commit()

    print("Database seeded successfully!")

if __name__ == "__main__":
    seed()
