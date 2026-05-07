# ===== Parent Class =====
class ApplicantForm:
    def __init__(self):
        self.name = ""
        self.qualification = ""
        self.gender = ""
        self.dob = ""

    def take_basic_input(self):
        self.name = input("Enter your name: ")
        self.qualification = input("Enter your qualification: ")
        self.gender = input("Enter your gender: ")
        self.dob = input("Enter your date of birth: ")

    def display_basic_info(self):
        print("\n--- Applicant Basic Information ---")
        print("Name:", self.name)
        print("Qualification:", self.qualification)
        print("Gender:", self.gender)
        print("DOB:", self.dob)


# ===== Child Class (Inheritance) =====
class JobApplication(ApplicantForm):
    def __init__(self):
        super().__init__()  # inherit parent properties
        self.area_of_interest = ""
        self.skills = ""
        self.experience = ""
        self.research_area = ""
        self.time_slot = ""
        self.location_choice = ""

    def take_job_input(self):
        # take parent input first
        super().take_basic_input()

        # take child input
        self.area_of_interest = input("Enter your area of interest in the company: ")
        self.skills = input("Enter your skills: ")
        self.experience = input("Enter your experience: ")
        self.research_area = input("Enter your preferred research area: ")
        self.time_slot = input("Enter your preferred time slot: ")
        self.location_choice = input("Enter your desired location: ")

    def display_full_info(self):
        # show parent info
        super().display_basic_info()

        # show child info
        print("\n--- Job Details ---")
        print("Area of Interest:", self.area_of_interest)
        print("Skills:", self.skills)
        print("Experience:", self.experience)
        print("Research Area:", self.research_area)
        print("Preferred Time Slot:", self.time_slot)
        print("Location Choice:", self.location_choice)


# ===== Create Object =====
applicant = JobApplication()

# ===== Take Input =====
applicant.take_job_input()

# ===== Display Info =====
applicant.display_full_info()