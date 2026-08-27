from django.shortcuts import render

def index(request):
    context = {
        "name": "Mohamed",
        "age": 22,
        "skills": [
            "Python",
            "Django",
            "JavaScript",
        ]
    }
    return render(request , 'portfolio/index.html' , context)