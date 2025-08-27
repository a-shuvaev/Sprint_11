from faker import Faker

class GenerateData:
    
    def __init__(self):
        self.fake = Faker()
        
    def generate_email(self):
        return self.fake.email(domain="alexshuva.com")
    
    def generate_password(self):
        return str(self.fake.password(length=8))