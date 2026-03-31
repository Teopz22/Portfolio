import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio.settings')
django.setup()

from main.models import Info, Education, Project, skills, contacts

# Clear existing data
Info.objects.all().delete()
Education.objects.all().delete()
Project.objects.all().delete()
skills.objects.all().delete()
contacts.objects.all().delete()

# Info
Info.objects.create(
    name="John Ryan V. Teope",
    age=21,
    title="Expiring IT Student",
    bio="I am an Information Technology student navigating the world of programming one bug at a time. While hardcore coding isn't my primary passion, I pride myself on my resilience, adaptability, and ability to push through complex technical challenges to get the job done. I am an aspiring digital artist who specializes in vector illustration, with strong confidence and expertise in Adobe Illustrator."
)

# Education
Education.objects.create(
    year=2021,
    school="Negros Oriental State University (NORSU)",
    degree="Bachelor of Science in Information Technology"
)

# Projects
Project.objects.create(
    title="NORSU BEACON",
    description="A web-based networking platform designed to bridge the gap between current students and alumni. It serves as a community hub where graduates can share industry experiences, offer guidance, and foster professional connections with students.",
    tools="PHP, MySQL, HTML/CSS"
)
Project.objects.create(
    title="Terminal Banking System",
    description="A console-based application that simulates core banking operations. It demonstrates fundamental programming concepts such as data handling, account management, and basic transaction processing.",
    tools="C++"
)
Project.objects.create(
    title="Hangman Game",
    description="A digital adaptation of the classic word-guessing game. It features logic-based gameplay where players must guess hidden words within a limited number of attempts before the complete figure is drawn.",
    tools="C++"
)

# Skills
skills.objects.create(skill="Graphic Design & Digital Illustration", level=90)
skills.objects.create(skill="Adobe Illustrator", level=85)
skills.objects.create(skill="Basic Programming (C++, PHP, HTML/CSS)", level=70)
skills.objects.create(skill="Database Fundamentals (MySQL)", level=65)
skills.objects.create(skill="Technical Paper Writing & Research", level=75)

# Contacts
contacts.objects.create(
    facebook="https://www.facebook.com/john.ryan.teope.2024",
    email="teopejohnryan@gmail.com",
    github="https://github.com"
)

print("✅ Database populated successfully!")