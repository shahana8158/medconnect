
# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from .forms import SignUpForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

class MyLoginView(LoginView):
    template_name = 'login.html'

@login_required
def dashboard(request):
    if request.user.role == 'DOCTOR':
        return render(request, 'doctor_dashboard.html')
    return render(request, 'patient_dashboard.html')
