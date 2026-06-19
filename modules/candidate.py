class Candidate:
    
    def __init__(self, name, email, skills, education, experience):
        self.name = name
        self.email = email
        self.skills = skills
        self.education = education
        self.experience = experience

    def display(self):
        return {
            "Name": self.name,
            "Email": self.email,
            "Skills": self.skills,
            "Education": self.education,
            "Experience": self.experience
        }