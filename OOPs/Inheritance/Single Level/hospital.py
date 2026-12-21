"""
2.	
A hospital tracks patients. The base Patient class stores name, age, and medical history. 
An InPatient subclass adds room number and daily charges. 
Question: Create a program to calculate the total bill for an inpatient who stayed for 7 days at ₹1500 per day.

"""

class Patient:
    def __init__(self,patient_name,patient_age,medical_history):
        self.patient_name = patient_name
        self.patient_age = patient_age
        self.medical_history = medical_history
        
class InPatient(Patient):
    def __init__(self, patient_name, patient_age, medical_history,room_number,daily_charges,days):
        super().__init__(patient_name, patient_age, medical_history)
        self.room_number = room_number
        self.daily_charges = daily_charges
        self.days = days
        
    def dispaly_patient_details(self):
        print(f"Patient Name : {self.patient_name}")
        print(f"Patient Age : {self.patient_age}")
        print(f"Medical History : {self.medical_history}")
        print(f"Patient Room Number : {self.room_number}")
        print(f"Daily Charges Applied : {self.daily_charges}/day")
        print(f"Admitted days : {self.days}")
        
    def total_bill(self):
        print(f"Total Amount to be paid : {self.days*self.daily_charges} Rupees")
        
        
patient_1 = InPatient("Sanket",23,"No",105,1500,7)
patient_1.dispaly_patient_details()
patient_1.total_bill()
