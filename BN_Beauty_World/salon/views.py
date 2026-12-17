from django.contrib import messages
from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import AppointmentForm
from .models import CarouselSlide, ServiceStyle


def home(request):
    slides = CarouselSlide.objects.filter(is_active=True)
    services = ServiceStyle.objects.filter(is_active=True)
    grouped_services = {
        "men": services.filter(category="men"),
        "women": services.filter(category="women"),
        "bridal": services.filter(category="bridal"),
        "nails": services.filter(category="nails"),
    }

    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your appointment request has been received. We will contact you to confirm it."
            )
            return redirect(reverse("home") + "#appointments")
        messages.error(request, "Please check the appointment form and correct the errors.")
    else:
        form = AppointmentForm()

    context = {
        "slides": slides,
        "grouped_services": grouped_services,
        "appointment_form": form,
    }
    return render(request, "salon/home.html", context)
