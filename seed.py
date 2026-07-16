import os
from sqlalchemy.orm import Session
from app.database import SessionLocal, engine
from app.models import Base, Pet, RescueCenter, User
from app.utils.security import get_password_hash

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

def seed_db():
    db = SessionLocal()
    
    try:
        # Check if already seeded, if so, delete existing to apply Chennai seed
        if db.query(RescueCenter).count() > 0:
            print("Clearing old data to apply Chennai-specific seed...")
            db.query(Pet).delete()
            db.query(RescueCenter).delete()
            db.commit()

        print("Seeding Chennai-specific database...")

        # Create an admin user if not exists
        admin = db.query(User).filter(User.email == "admin@pawsandhearts.org").first()
        if not admin:
            admin = User(
                email="admin@pawsandhearts.org",
                password_hash=get_password_hash("password123"),
                first_name="Karthik",
                last_name="R",
                role="admin",
                phone="9876543210"
            )
            db.add(admin)

        # Chennai Rescue Centers
        centers = [
            RescueCenter(
                name="Blue Cross of India",
                description="Located in Guindy, Blue Cross of India is one of the country's oldest animal welfare organizations, running extensive rescue, shelter, and medical programs for stray animals.",
                address="72, Velachery Road, Guindy",
                city="Chennai",
                state="Tamil Nadu",
                phone="044-22362846",
                email="bluecross@example.com",
                website="https://bluecross.example.com",
                image="https://upload.wikimedia.org/wikipedia/commons/2/20/Letnie_vol%27ery.jpg"
            ),
            RescueCenter(
                name="Besant Memorial Animal Dispensary (BMAD)",
                description="BMAD in Besant Nagar provides critical trauma care and sheltering for street dogs, cats, and large animals. They run frequent adoption drives by the beach.",
                address="2, Arundale Beach Road, Besant Nagar",
                city="Chennai",
                state="Tamil Nadu",
                phone="9876543211",
                email="bmad@example.com",
                website="https://bmad.example.com",
                image="https://upload.wikimedia.org/wikipedia/commons/1/1e/Dog_in_animal_shelter_in_Washington%2C_Iowa.jpg"
            ),
            RescueCenter(
                name="People For Animals (PFA) Chennai",
                description="Based near Red Hills, PFA focuses on rescuing animals from abuse, running shelters, and promoting animal rights education in local communities.",
                address="Red Hills",
                city="Chennai",
                state="Tamil Nadu",
                phone="9876543212",
                email="pfa.chennai@example.com",
                website="https://pfa.example.com",
                image="https://upload.wikimedia.org/wikipedia/commons/5/5a/Centro_de_Controle_de_Zoonoses_do_Distrito_Federal_%2816257235113%29.jpg"
            ),
            RescueCenter(
                name="SCAN Foundation",
                description="SCAN Foundation works aggressively on ABC (Animal Birth Control) programs and stray feeding drives across Anna Nagar and Mogappair.",
                address="Anna Nagar",
                city="Chennai",
                state="Tamil Nadu",
                phone="9876543213",
                email="scan@example.com",
                website="https://scan.example.com",
                image="/static/images/scan_shelter_1784215887985.jpg"
            )
        ]
        
        db.add_all(centers)
        db.flush() # flush to get IDs
        
        # Featured Pets (Authentic Chennai focus)
        pets = [
            Pet(
                name="Bella",
                species="Dog",
                breed="Indian Indie",
                gender="Female",
                age=2,
                size="Medium",
                description="Bella was rescued near the Guindy industrial estate. She is a classic resilient Indian street dog—incredibly smart, fiercely loyal, and great with apartment living.",
                image="https://upload.wikimedia.org/wikipedia/commons/d/d2/An_Indie_on_Chirala_beach.jpg",
                rescue_center_id=centers[0].id,
                adoption_status="available"
            ),
            Pet(
                name="Rocky",
                species="Dog",
                breed="Labrador Retriever",
                gender="Male",
                age=1,
                size="Large",
                description="Rocky was surrendered to BMAD when his family moved out of the city. He is a high-energy Labrador who loves running on Besant Nagar beach.",
                image="https://upload.wikimedia.org/wikipedia/commons/1/18/Indian_Pariah_Dog_named_Scratchy_standing.jpg",
                rescue_center_id=centers[1].id,
                adoption_status="available"
            ),
            Pet(
                name="Milo",
                species="Dog",
                breed="Beagle",
                gender="Male",
                age=3,
                size="Medium",
                description="Milo is a friendly Beagle rescued from an abandoned property in Anna Nagar. He is food-motivated, leash-trained, and ready for a quiet home.",
                image="https://upload.wikimedia.org/wikipedia/commons/5/50/Kukur_Tihar_2.jpg",
                rescue_center_id=centers[3].id,
                adoption_status="available"
            ),
            Pet(
                name="Chai",
                species="Cat",
                breed="Indian Billi (Mix)",
                gender="Female",
                age=1,
                size="Small",
                description="Chai was found hiding under a tea stall in T Nagar. She is very shy at first but purrs endlessly once she trusts you.",
                image="https://upload.wikimedia.org/wikipedia/commons/7/7a/Black_cat_Animal_Rescue_GalawebDesign.jpg",
                rescue_center_id=centers[0].id,
                adoption_status="available"
            ),
            Pet(
                name="Sheru",
                species="Dog",
                breed="Indian Indie",
                gender="Male",
                age=4,
                size="Medium",
                description="Sheru is a calm, senior street dog who spent years near the Marina. He is now looking for a quiet retirement home where he can snooze on a cool tile floor.",
                image="https://upload.wikimedia.org/wikipedia/commons/1/1c/Indian_Pariah_Dog_on_the_streets_of_Mumbai%2C_India.jpg",
                rescue_center_id=centers[1].id,
                adoption_status="available"
            ),
            Pet(
                name="Simba",
                species="Cat",
                breed="Persian",
                gender="Male",
                age=5,
                size="Medium",
                description="Simba is a regal Persian who requires regular grooming to cope with the Chennai humidity. He is calm and completely unbothered by dogs.",
                image="https://upload.wikimedia.org/wikipedia/commons/d/d6/Indian_pariah_dog_puppy_litter.jpg",
                rescue_center_id=centers[2].id,
                adoption_status="available"
            )
        ]
        
        db.add_all(pets)
        db.commit()
        
        print("Database seeded successfully with Chennai-specific centers and pets.")
        
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_db()
