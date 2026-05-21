from django.shortcuts import render, redirect
from .forms import UserRegistrationForm

# Create your views here.
def register_user(request):
    if request.method == 'POST':  # check whether the incoming request is a POST submission
        form = UserRegistrationForm(request.POST)  # bind posted data to the registration form
        if form.is_valid():  # validate the submitted form data
            form.save()  # save a new user record if the form is valid
            return redirect('login')  # redirect the user to the login page after successful registration
    else:  # if the request is not a POST, prepare an empty registration form
        form = UserRegistrationForm()  # instantiate an empty registration form for GET requests
    return render(request, 'registration/registration.html', {'form': form})  # render the registration page with the form context
# end of register_user view
            