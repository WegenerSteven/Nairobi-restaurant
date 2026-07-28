from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def home(request):
    return render(
        request,
        "home.html",
        {
            "title": "Nairobi CBD Restaurant",
            "tagline": "Fresh flavors, warm hospitality, and a true taste of Nairobi.",
        },
    )


def menu(request):
    dishes = [
        {"name": "Nyama Choma Plate", "price": 1200},
        {"name": "Pilau", "price": 800},
        {"name": "Chicken Shawarma", "price": 700},
        {"name": "Beef Burger", "price": 850},
        {"name": "Chapati & Stew", "price": 600},
    ]
    return render(request, "menu.html", {"dishes": dishes})


def about(request):
    return render(request, "about.html", {
        "story": "Nairobi CBD Restaurant was founded to bring the comfort of home-cooked meals and the energy of the city together. We serve delicious meals made with local ingredients, friendly service, and a warm atmosphere that welcomes families, workers, and visitors alike."
    })

def contact(request):
    return render(request, "contact.html", {
        "address": "Kenyatta Avenue, Nairobi CBD",
        "phone": "+254 700 123 456",
        "map_url": "https://maps.google.com/?q=Nairobi+CBD"
    })
