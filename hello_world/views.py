from django.shortcuts import render

# Create your views here.
def hello_world(requstes):
    return render(requstes, 'hello_world.html', {})