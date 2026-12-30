"""
4.	An AI weather system uses two models: 
TemperatureModel and WindModel. 
Both define predict_weather(). 
The ForecastSystem class inherits from both.
Question: How can the system combine predictions into one final forecast?
Hint: Use super() so the final prediction is the average of both models.
"""

class TemperatureModel:
    def check_temp(self,temp,speed):
        self.temp = temp
        
        # if 20 <= temp <= 24:
        #     print("Good Condition")
        # elif 25 <= temp <= 29:
        #     print("Normal Condition")
        # else:
        #     print("Bad Condtion")
            
        super().check_speed(speed)

class WindModel:
    def check_speed(self,speed):
        self.speed = speed
        
        # if 5 <= speed <= 10:
        #     print("Good Speed")
        # elif 11 <= speed <= 18:
        #     print("Normal Speed")
        # else:
        #     print("Bad Speed")

class ForecastSystem(TemperatureModel,WindModel):
    def predict_forecast(self,temp,speed):
        super().check_temp(temp,speed)
        print("Forecast Conditions are as follows:")
        
        if 20 <= temp <= 24:
            print(f"Good Condition with {self.temp}°C")
        elif 25 <= temp <= 29:
            print(f"Normal Condition with {self.temp}°C")
        else:
            print(f"Bad Condtion with {self.temp}°C")
            
        if 5 <= speed <= 10:
            print(f"Good Speed with {self.speed} mph")
        elif 11 <= speed <= 18:
            print(f"Normal Speed with {self.speed} mph")
        else:
            print(f"Bad Speed with {self.speed} mph")
            
        avg = (self.temp + self.speed) / 2
        print(f"Final Forecast avreage is {avg}")
        
F = ForecastSystem()
F.predict_forecast(22,6)

