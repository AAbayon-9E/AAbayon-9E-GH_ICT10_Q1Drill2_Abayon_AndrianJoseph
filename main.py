# generating and displaying
from pyscript import display, document 


def generating_data(e):
    name = document.getElementById("student_name").value
    age = document.getElementById("Age").value
    school = document.getElementById("School").value

    document.getElementById("profile").innerText = ""

    message = f'''       

    message:
    I am {name}, a {age} year old student from {school} and it is nice to meet you!
    '''

    display(message, target="profile")



