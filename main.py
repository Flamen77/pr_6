from user import User
from shape import Circle, Rectangle, Triangle

user = User()
user.set_name("Іван Петренко")
user.set_email("ivan@example.com")
user.set_password("secure123")

print(user.get_name())
print(user.get_email())
print(user.get_password())

circle = Circle(5)
rectangle = Rectangle(4, 6)
triangle = Triangle(3, 8)

print(circle.calculate_area())
print(rectangle.calculate_area())
print(triangle.calculate_area())

shapes = [circle, rectangle, triangle]
for shape in shapes:
    print(shape.calculate_area())