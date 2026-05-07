class ApplicantForm:
    def __init__(self):
        self.name = ""
        self.qualification = ""
        self.gender = ""
        self.dob = ""
        self.area_of_interest = ""
        self.skills = ""
        self.experience = ""
        self.research_area = ""
        self.time_slot = ""
        self.location_choice = ""

    def take_input(self):
        self.name = input("Enter your name: ")
        self.qualification = input("Enter your qualification: ")
        self.gender = input("Enter your gender: ")
        self.dob = input("Enter your date of birth: ")
        self.area_of_interest = input("Enter your area of interest in the company: ")
        self.skills = input("Enter your skills: ")
        self.experience = input("Enter your experience: ")
        self.research_area = input("Enter your preferred research area: ")
        self.time_slot = input("Enter your preferred time slot: ")
        self.location_choice = input("Enter your desired location: ")

    def display_info(self):
        print("\n--- Applicant Information ---")
        print("Name:", self.name)
        print("Qualification:", self.qualification)
        print("Gender:", self.gender)
        print("DOB:", self.dob)
        print("Area of Interest:", self.area_of_interest)
        print("Skills:", self.skills)
        print("Experience:", self.experience)
        print("Research Area:", self.research_area)
        print("Preferred Time Slot:", self.time_slot)
        print("Location Choice:", self.location_choice)


# ===== Create Object =====
applicant = ApplicantForm()

# ===== Take Input =====
applicant.take_input()

# ===== Display Data =====
applicant.display_info()