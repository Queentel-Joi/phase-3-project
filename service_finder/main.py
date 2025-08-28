import click
from sqlalchemy import func
from .database import get_session
from .models import County, Service, ContactInfo

# ---------------------
# Validation functions
# ---------------------
def validate_email(email):
    return "@" in email and "." in email

def validate_phone(phone):
    return phone.isdigit() and 8 <= len(phone) <= 12

# ---------------------
# CLI functions

def show_menu():
    click.secho("\nService Finder CLI", fg="cyan", bold=True)
    click.secho("1. List Counties", fg="cyan")
    click.secho("2. List Services in a County", fg="cyan")
    click.secho("3. Find a Service", fg="cyan")
    click.secho("4. Add a New Service", fg="cyan")
    click.secho("5. Exit", fg="cyan")

def list_counties():
    with next(get_session()) as session:
        counties = session.query(County).all()
        click.echo("Counties:")
        for c in counties:
            click.echo(f"- {c.name}")

def list_services():
    county_name = click.prompt("Enter County name")
    with next(get_session()) as session:
        county = session.query(County).filter(func.lower(County.name) == county_name.lower()).first()
        if county:
            click.echo(f"Services in {county.name}:")
            for service in county.list_services():  # Using aggregate method
                click.echo(f"- {service['name']}: {service['description']}")
        else:
            click.echo("County not found.")

def find_service():
    county_name = click.prompt("Enter County name")
    service_name = click.prompt("Enter Service name")
    with next(get_session()) as session:
        service = (
            session.query(Service)
            .join(County)
            .filter(
                func.lower(County.name) == county_name.lower(),
                func.lower(Service.name) == service_name.lower()
            )
            .first()
        )
        if service:
            click.echo(f"\nService: {service.name}")
            click.echo(f"County: {service.county.name}")
            click.echo(f"Description: {service.description}")
            click.echo("Contacts:")
            for c in service.get_contacts():  # Using aggregate method
                click.echo(f"- Office: {c['office']}, Phone: {c['phone']}, Email: {c['email']}")
        else:
            click.echo("Service not found.")

def add_service():
    county_name = click.prompt("Enter County name")
    service_name = click.prompt("Enter Service name")
    description = click.prompt("Enter Service description")
    office = click.prompt("Enter Office location")
    phone = click.prompt("Enter Phone number")
    email = click.prompt("Enter Email address")

    if not validate_email(email):
        click.echo("Invalid email format.")
        return
    if not validate_phone(phone):
        click.echo("Invalid phone number format.")
        return

    with next(get_session()) as session:
        county = session.query(County).filter(func.lower(County.name)==county_name.lower()).first()
        if not county:
            county = County(name=county_name)
            session.add(county)
            session.commit()

        service = Service(name=service_name, description=description, county=county)
        session.add(service)
        session.commit()

        contact = ContactInfo(
            office_location=office,
            phone_number=phone,
            email=email,
            service=service
        )
        session.add(contact)
        session.commit()

        click.echo(f"Service '{service_name}' added successfully to {county_name}!")

# ---------------------
# Main loop
# ---------------------
def main():
    while True:
        show_menu()
        choice = click.prompt("Enter an option", type=int)
        if choice == 1:
            list_counties()
        elif choice == 2:
            list_services()
        elif choice == 3:
            find_service()
        elif choice == 4:
            add_service()
        elif choice == 5:
            click.echo("Goodbye!")
            break
        else:
            click.echo("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
