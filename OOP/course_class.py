# A class is a blueprint. Here, the blueprint is for a Course.
class Course:

    # __init__ runs automatically when a new Course is created.
    # It stores the course name and duration.
    def __init__(self, c_name, duration):
        self.c_name = c_name
        self.duration = duration

    # Method that gives back the course name
    def get_c_name(self):
        return self.c_name

    # Method that gives back the duration
    def get_duration(self):
        return self.duration


# Create an object (a real Course) from the blueprint
c1 = Course("Python", 100)

college = "Saraswati"

# Call the methods using a dot and brackets
c_name = c1.get_c_name()
duration = c1.get_duration()

print("My course is", c_name, "of duration", duration, "hr at", college)