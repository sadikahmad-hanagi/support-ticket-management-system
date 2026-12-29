from django.shortcuts import render, redirect
from django.contrib import messages

from .forms import CustomerRegistrationForm
from .models import User


def register(request):
    if request.user.is_authenticated:
        if request.user.role == User.Role.AGENT:
            return redirect("agent_queue")

        return redirect("tickets")

    if request.method == "POST":
        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.role = User.Role.CUSTOMER
            user.save()

            messages.success(
                request, "Account created successfully. You can now log in."
            )

            return redirect("login")
    else:
        form = CustomerRegistrationForm()

    return render(request, "accounts/register.html", {"form": form})
