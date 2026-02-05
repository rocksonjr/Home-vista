from dbm.sqlite3 import DELETE_KEY

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from .db import users_collection
from .models import ContactMessage
from .models import Property
from .models import PropertyInquiry
from bson import ObjectId
from django.conf import settings



# -------------------------
# HOME PAGE
# -------------------------
def home(request):
    return render(request, 'home.html')

# -------------------------
# ABOUT PAGE
# -------------------------
def about(request):
    return render(request, 'about.html')

# -------------------------
# CONTACT PAGE
# -------------------------
def contact(request):
    if request.method == "POST":
        ContactMessage.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            message=request.POST['message']
        )
        messages.success(request, "Message sent successfully!")
        return redirect('contact')

    return render(request, 'contact.html')

# -------------------------
# SIGN UP
# -------------------------
def signup(request):
    if request.method == "POST":
        firstname = request.POST["firstname"]
        lastname = request.POST["lastname"]
        email = request.POST["email"]
        password = request.POST["password"]
        if users_collection.find_one({"email": email}):
            return render(request, "signup.html", {"error": "Email already exists"})
        users_collection.insert_one({
            "firstname": firstname,
            "lastname": lastname,
            "email": email,
            "password": password
        })
        return redirect("signin")
    return render(request, "signup.html")


# -------------------------
# LOGIN
# -------------------------
def signin(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]

        user = users_collection.find_one({
            "email": email,
            "password": password
        })

        if user:
            # ✅ store user info in session
            request.session["user_name"] = user.get("firstname", "User")
            request.session["user_email"] = user.get("email")

            return redirect("home")
        else:
            return render(request, "login.html", {"error": "Invalid credentials"})

    return render(request, "login.html")

# -------------------------
# LOGOUT
# -------------------------
def logout_view(request):
    request.session.flush()   # ✅ clears session
    messages.info(request, "Logged out successfully!")
    return redirect("signin")

# -------------------------
# ADD PROPERTY
# -------------------------
from django.core.files.storage import FileSystemStorage

def add_property(request):
    if request.method == "POST":
        property_id = request.session.get("property_id")

        if not property_id:
            messages.error(request, "Session expired. Start again.")
            return redirect("sell")

        image_path = None
        if request.FILES.get("image"):
            fs = FileSystemStorage()
            image = request.FILES["image"]
            image_path = fs.save(image.name, image)

        properties_collection.update_one(
            {"_id": ObjectId(property_id)},
            {"$set": {
                "title": request.POST.get("title"),
                "property_type": request.POST.get("property_type"),
                "price": request.POST.get("price"),
                "area": request.POST.get("area"),
                "city": request.POST.get("city"),
                "description": request.POST.get("description"),
                "image": image_path   # ✅ saved
            }}
        )

        messages.success(request, "Property added successfully!")
        return redirect("property_list")

    return render(request, "add_property.html")

# -------------------------
# PROPERTY LIST
# -------------------------
def property_list(request):
    properties = list(properties_collection.find())

    for p in properties:
        p["id"] = str(p["_id"])

    return render(request, "property.html", {
        "properties": properties,
        "MEDIA_URL": settings.MEDIA_URL,
        "current_user_email": request.session.get("user_email")
    })


# -------------------------
# SELL PROPERTY (same as add)
# -------------------------
from pymongo.errors import DuplicateKeyError
from .db import properties_collection

def sell(request):
    if request.method == "POST":
        phone = request.POST.get("phone")

        data = {
            "role": request.POST.get("role"),
            "purpose": request.POST.get("purpose"),
            "phone": phone,

            # ✅ OWNER INFO
            "owner_email": request.session.get("user_email")
        }

        result = properties_collection.insert_one(data)

        request.session["property_id"] = str(result.inserted_id)
        return redirect("/sample/add_property")

    return render(request, "sell.html")

# --------------------------------------------------
# DELETE
# --------------------------------------------------

from bson import ObjectId
from .db import properties_collection

def delete_property(request, id):
    if request.method == "POST":
        property_obj = properties_collection.find_one(
            {"_id": ObjectId(id)}
        )

        # ❌ If property not found or not owner
        if not property_obj or property_obj.get("owner_email") != request.session.get("user_email"):
            messages.error(request, "You are not allowed to delete this property.")
            return redirect("property_list")

        properties_collection.delete_one({"_id": ObjectId(id)})
        messages.success(request, "Property deleted successfully!")

    return redirect("property_list")
