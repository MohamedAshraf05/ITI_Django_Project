from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    context = """
    <h1>Hello, I'm Mohamed Ashraf</h1>

    <h2>About Me</h2>
    <p>
        I am Mohamed Ashraf Abd El-Gaber Tawfik, a Computer Science student
        at Minya University, Faculty of Science, IT Department.
    </p>

    <h2>Education</h2>
    <p>
        Major: Information Technology (IT)
    </p>
    <p>
        University: Minya University
    </p>
    <p>
        Expected Graduation: 2027
    </p>

    <h2>Technical Skills</h2>
    <ul>
        <li>Python</li>
        <li>Django & Django REST Framework</li>
        <li>JavaScript</li>
        <li>React</li>
        <li>HTML & CSS</li>
        <li>SQL & Databases</li>
        <li>Git & GitHub</li>
        <li>Docker</li>
    </ul>

    <h2>Volunteer Work</h2>
    <p>
        I am an active member of Enactus Minya University, where I have
        contributed to technology and project development and I was Project management Team Leader.
    </p>

    <p>
        I also participated in IEEE Minia University Student Branch and
        worked as a Treasurer.
    </p>

    <h2>Projects & Achievements</h2>
    <p>
        I worked on Project Plastix, a project focused on producing
        recycled PVC bricks. The project won the BASF Excellence Award.
    </p>

    <h2>Interests</h2>
    <ul>
        <li>Artificial Intelligence</li>
        <li>Web Development</li>
        <li>Software Engineering</li>
        <li>Problem Solving</li>
        <li>Technology & Innovation</li>
    </ul>

    <h2>Contact</h2>
    <p>
        GitHub: MohamedAshraf05
    </p>
    """

    return HttpResponse(context)