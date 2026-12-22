"""
6.	A passenger books a flight, then an international flight requiring passport validation.
Inheritance Chain: Flight → PassengerFlight → InternationalFlight
Class Method: Count total flights booked.
Static Method: Validate if a passport number length is exactly 8 characters.
Question: Build the hierarchy. Use the class method to track bookings. Use the static method to validate passport numbers.

"""

class Flight:
    flight_booked = 0
    
    def __init__(self,name):
        self.name = name
        Flight.count()
        
    @classmethod
    def count(cls):
        Flight.flight_booked += 1
        
    @classmethod
    def display_count(cls):
        return f"Total Flights : {Flight.flight_booked}"
    
class PassengerFlight(Flight):
    def __init__(self, name,carries):
        super().__init__(name)
        self.carries = carries
        
class InternationalFlight(PassengerFlight):
    def __init__(self, name, carries,type):
        super().__init__(name, carries)
        self.type = type
        
    @staticmethod
    def validate_passno(passport_no):
        passport_no = str(passport_no)
        if len(passport_no) == 8:
            return "Valid"
        else:
            return "Invalid"
        
flight1 = Flight("Indigo")
flight1 = PassengerFlight("Star","Passenger")
flight1 = InternationalFlight("Boeing","Parcel","Cargo")

print(Flight.display_count())
print(PassengerFlight.display_count())
print(InternationalFlight.display_count())
print(flight1.display_count())

print(InternationalFlight.validate_passno(12345678))
