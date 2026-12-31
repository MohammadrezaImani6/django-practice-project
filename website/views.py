from django.shortcuts import render, redirect
from .forms import ContactForm


def index(request):
    return render(request, "website/index.html")


def about(request):
    return render(request, "website/about.html")


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("website:contact")

    else:
        form = ContactForm()

    contex = {"form": form}
    return render(request, "website/contact.html", contex)


def test(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "website/index.html")

    else:
        form = ContactForm()

    contex = {"form": form}
    return render(request, "website/test.html", contex)
