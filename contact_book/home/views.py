from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact


def home(request):
    contacts = Contact.objects.all()
    return render(request, "home.html", {"contacts": contacts})


def add_contact(request):
    if request.method == "POST":
        name = request.POST["name"]
        number = request.POST["number"]
        email = request.POST["email"]
        dob = request.POST["dob"]

        Contact.objects.create(
            name=name,
            number=number,
            email=email,
            dob=dob
        )

        return redirect("home")

    return render(request, "add_contact.html")


def delete_contact(request, id):
    contact = get_object_or_404(Contact, id=id)
    contact.delete()
    return redirect("home")

def edit_contact(request, id):
    contact = get_object_or_404(Contact, id=id)
    if request.method == "POST":
        contact.name = request.POST["name"]
        contact.number = request.POST["number"]
        contact.email = request.POST["email"]
        contact.dob = request.POST["dob"]
        contact.save()
        return redirect("home")
    return render(request, "edit_contact.html", {"contact": contact})
