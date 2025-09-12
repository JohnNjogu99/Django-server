#from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader  # Import the template loader
from .models import Member # Import the Member model

def member(request):
    mymember = Member.objects.all().values()
    template = loader.get_template('all_members.html')  # Load the template
    context = {
        'mymember': mymember,
    }   # Context to pass to the template
    return HttpResponse(template.render(context, request)) # Render the template with context and return as HttpResponse

def details(request,id):
    mymember = Member.objects.get(id=id)
    template = loader.get_template('details.html')  # Load the template
    context = {
        'mymember': mymember,
    }   # Context to pass to the template
    return HttpResponse(template.render(context, request)) # Render the template with context and return as HttpResponse


""""Creates a mymembers object with all the values of the Member model.
Loads the all_members.html template.
Creates an object containing the mymembers object.
Sends the object to the template.
Outputs the HTML that is rendered by the template.#"""
# Create your views here.
