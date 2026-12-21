"""
8.	
A streaming service offers movies. 
The base Movie class stores title, duration, and rating. 
A StreamingMovie subclass adds platform and cost per hour. 
Question: Create a program to calculate the streaming cost of a 2.5-hour movie at ₹50 per hour.

"""

class Movie:
    def __init__(self,title,duration,rating):
        self.title = title
        self.duration = duration
        self.rating = rating
        
class StreamingMovie(Movie):
    def __init__(self, title, duration, rating,platform,cost_per_hour):
        super().__init__(title, duration, rating) 
        self.platform = platform
        self.cost_per_hour = cost_per_hour
        
    def streaming_cost(self):
        print(f"Cost of streaming : {self.duration*self.cost_per_hour}")

movie1 = StreamingMovie("Hubballi Hunters",2.5,5.0,"Amazon Prime",50)
movie1.streaming_cost()
