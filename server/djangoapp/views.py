from .restapis import get_request, analyze_review_sentiments, post_review
from .restapis import get_request, analyze_review_sentiments, post_review
from .models import CarMake, CarModel
from .populate import initiate
# Uncomment the required imports before adding the code

# from django.shortcuts import render
# from django.http import HttpResponseRedirect, HttpResponse
from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import logout
# from django.contrib import messages
# from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt
# from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

# Create a `logout_request` view to handle sign out request
# def logout_request(request):
# ...

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...

# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...

def logout_request(request):
    logout(request)
    return JsonResponse({"userName": ""})

@csrf_exempt
def registration(request):
    data = json.loads(request.body)
    u, p, fn, ln, em = data["userName"], data["password"], data["firstName"], data["lastName"], data["email"]
    if User.objects.filter(username=u).exists():
        return JsonResponse({"userName": u, "error": "Already Registered"})
    user = User.objects.create_user(username=u, first_name=fn, last_name=ln, password=p, email=em)
    login(request, user)
    return JsonResponse({"userName": u, "status": "Authenticated"})

def get_cars(request):
    if CarMake.objects.count() == 0: initiate()
    cars = [{"CarModel": c.name, "CarMake": c.car_make.name} for c in CarModel.objects.select_related("car_make")]
    return JsonResponse({"CarModels": cars})

def get_dealerships(request, state="All"):
    ep = "/fetchDealers" if state=="All" else f"/fetchDealers/{state}"
    return JsonResponse({"status":200, "dealers":get_request(ep)})

def get_dealer_details(request, dealer_id):
    return JsonResponse({"status":200, "dealer":get_request(f"/fetchDealer/{dealer_id}")}) if dealer_id else JsonResponse({"status":400})

def get_dealer_reviews(request, dealer_id):
    revs = get_request(f"/fetchReviews/dealer/{dealer_id}") or []
    for r in revs:
        s = analyze_review_sentiments(r["review"])
        r["sentiment"] = s["sentiment"] if s else "neutral"
    return JsonResponse({"status":200, "reviews":revs})

def add_review(request):
    if request.user.is_anonymous: return JsonResponse({"status":403, "message":"Unauthorized"})
    try: post_review(json.loads(request.body)); return JsonResponse({"status":200})
    except: return JsonResponse({"status":401, "message":"Error in posting review"})

def get_dealerships(request, state="All"):
    ep = "/fetchDealers" if state=="All" else f"/fetchDealers/{state}"
    return JsonResponse({"status":200, "dealers":get_request(ep)})

def get_dealer_details(request, dealer_id):
    return JsonResponse({"status":200, "dealer":get_request(f"/fetchDealer/{dealer_id}")}) if dealer_id else JsonResponse({"status":400})

def get_dealer_reviews(request, dealer_id):
    revs = get_request(f"/fetchReviews/dealer/{dealer_id}") or []
    for r in revs:
        s = analyze_review_sentiments(r["review"])
        r["sentiment"] = s["sentiment"] if s else "neutral"
    return JsonResponse({"status":200, "reviews":revs})

def add_review(request):
    if request.user.is_anonymous: return JsonResponse({"status":403, "message":"Unauthorized"})
    try: post_review(json.loads(request.body)); return JsonResponse({"status":200})
    except: return JsonResponse({"status":401, "message":"Error in posting review"})
