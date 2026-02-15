class PhoneBook:
    phone_directory = []
    
    def __init__(self, name, phone_number):
        self.name = name
        self.phone_number = phone_number
        PhoneBook.phone_directory.append(self)
        
    def show_contact(self):
        return f"{self.name}: {self.phone_number}"
    @classmethod
    def show_all_contacts(cls):
        if len(cls.phone_directory)==0:
            return "No contacts in the phone book."
        else:
            for contact in cls.phone_directory:
                print(contact.show_contact())
c1 = PhoneBook("Alice", "123-456-7890")
c2 = PhoneBook("Bob", "987-654-3210")
#print(PhoneBook.phone_directory)
#print(c1.show_contact())
#print(c2.show_contact())

PhoneBook.show_all_contacts()