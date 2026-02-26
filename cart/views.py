from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound

# Create your views here.

# def january (requrst):
#   return HttpResponse("This Python Class!")

# def feb(request):
#   return HttpResponse(" I will be serious with my classs")

# def march(request):
#   return HttpResponse("I will be serious with my django class")

# multiple routing using single function

def monthly_challenge(request, month):
  challenge_text = None
  if month == "january":
    challenge_text ="This Python Class"
  elif month == "feb":
    challenge_text = " I will be serious with my classs"
  elif month == "march":
    challenge_text ="I will be serious with my django class"
  else:
    return HttpResponseNotFound("This month not support")
  
  return HttpResponse(challenge_text)