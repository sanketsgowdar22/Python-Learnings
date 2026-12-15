"""
Movie Class
Create a Movie class with:
    State:name,rating
    Instance Method:display_rating()
Task:Display movie name and rating
"""

class Movie():
    count = 0
    
    def state(self):
        self.name = input("Enter your Title of the Movie:")
        self.rating = float(input("Enter your ratings for the movie:"))
    
    def display_rating(self):
        Movie.count += 1
        if self.rating <= 5:
            print(f"The rating of the movie {self.name}, is {self.rating} stars out of 5.")
 
movie_1 = Movie()       
movie_1.state()
movie_1.display_rating()

movie_2 = Movie()       
movie_2.state()
movie_2.display_rating()
