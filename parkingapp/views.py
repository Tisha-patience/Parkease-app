from django.shortcuts import render,redirect
from .forms import VehicleForm  
from .models import Vehicle  
from  django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404

# Create your views here. 
@login_required
def parking_list(request):  # define a view function named parking_list that accepts an HTTP request
    parking = Vehicle.objects.all()  # query all Vehicle objects from the database and store them in parkings
    return render(request,"parking_list.html", {"parking": parking})  # render the parking_list template with the parkings context

@login_required
def parking_reg(request):  # define a view function named parking_reg that accepts an HTTP request
    if request.method == 'POST':  # check whether the request is a POST submission
        form = VehicleForm(request.POST)  # instantiate a VehicleForm with submitted POST data
        if form.is_valid():
            vehicle = form.save(commit=False)
            vehicle.save()  
            vehicle.parking_charge = vehicle.calculate_parking_charge()
            vehicle.save()
            return redirect('parking_list')  # redirect to the parking_list view after saving
    else:  # if the request is not POST
        form = VehicleForm()  # instantiate an empty VehicleForm for the GET request
    return render(request, "parking_reg.html", {"form":form})  # render the parking_reg template with the form context

@login_required
def edit_parking_reg(request,pk):
    parking = get_object_or_404(Vehicle,pk=pk)
    if request.method == 'POST':
        form = VehicleForm(request.POST, instance=parking)
        if form.is_valid():
            form.save()
            return redirect('parking_list')
    else:
        form = VehicleForm(instance=parking)
    return render(request, "parking_reg.html", {"form":form})

@login_required
def delete_parking_reg(request,pk):
    parking = get_object_or_404(Vehicle,pk=pk)
    parking.delete()
    return redirect('parking_list')

