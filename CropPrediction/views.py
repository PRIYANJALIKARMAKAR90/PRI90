from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
import os
import pickle
import sklearn

model_path = os.path.join(settings.BASE_DIR, "model.pkl")
with open(model_path, "rb") as file:
    model = pickle.load(file)

def home (request):
    pred = None
    if request.method == "POST":
        temperature = float(request.POST['temperature'])
        humidity = float(request.POST['humidity'])
        phlabel = float(request.POST['phlabel'])
        water = float(request.POST['water'])
        season = float(request.POST['season'])

        pred = model.predict([[temperature, humidity, phlabel, water, season]]) 

    context = {
        "prediction" : pred
    }   
        
    return render(request, "index.html", context)


def about (request):
    return HttpResponse("This is about Page")


def contact (request):
    return HttpResponse("This is Contact Page")