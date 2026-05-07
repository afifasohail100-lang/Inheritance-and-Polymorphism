# Base Class
class Applicant:
    def __init__(self, name, qualification, gender, dob):
        self.name = name
        self.qualification = qualification
        self.gender = gender
        self.dob = dob

    def display_info(self):
        print("\n--- Applicant Basic Info ---")
        print("Name:", self.name)
        print("Qualification:", self.qualification)
        print("Gender:", self.gender)
        print("DOB:", self.dob)


# Derived Class (Inheritance)
class JobApplicant(Applicant):
    def __init__(self, name, qualification, gender, dob,
                 area_of_interest, skills, experience,
                 research_area, time_slot, location_choice):
        
        # calling parent constructor
        super().__init__(name, qualification, gender, dob)

        self.area_of_interest = area_of_interest
        self.skills = skills
        self.experience = experience
        self.research_area = research_area
        self.time_slot = time_slot
        self.location_choice = location_choice

    # Polymorphism (method overriding)
    def display_info(self):
        super().display_info()
        print("\n--- Job Details ---")
        print("Area of Interest:", self.area_of_interest)
        print("Skills:", self.skills)
        print("Experience:", self.experience)
        print("Research Area:", self.research_area)
        print("Preferred Time Slot:", self.time_slot)
        print("Location Choice:", self.location_choice)


# ===== Taking Input =====
name = input("Enter your name: ")
qualification = input("Enter your qualification: ")
gender = input("Enter your gender: ")
dob = input("Enter your date of birth: ")
area = input("Enter your area of interest in the company: ")
skills = input("Enter your skills: ")
experience = input("Enter your experience: ")
research = input("Enter your preferred research area: ")
time_slot = input("Enter your preferred time slot: ")
location = input("Enter your desired location: ")

# ===== Creating Object =====
applicant = JobApplicant(
    name, qualification, gender, dob,
    area, skills, experience,
    research, time_slot, location
)

# ===== Calling Method =====
applicant.display_info()