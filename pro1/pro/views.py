from django.shortcuts import render
from .models import chaiVarity , store
from django.shortcuts import get_object_or_404
from .forms import chaiVarityForm

# Create your views here.
def project1_home(request):
    chai_varieties = chaiVarity.objects.all() # here we are fetching all the chai varieties from the database and sending it to the template
    return render(request , 'pro/all_pro.html', {'chai_varieties': chai_varieties} )
    
def chai_details(request, chai_id): 
    chai = get_object_or_404(chaiVarity, id=chai_id) # Fetch the chai variety or return 404 if not found with given id which is passed in the URL
    return render(request, 'pro/chai_details.html', {'chai': chai})

def chai_store_view(request ):
    stores = None 
    if request.method == 'POST':
        form = chaiVarityForm(request.POST) # if the request method is POST then we are creating an instance of chaiVarityForm with the data from the request
        if form.is_valid():
            selected_chai = form.cleaned_data['chai_varity'] # if the form is valid then we are getting the selected chai variety from the form
            stores = store.objects.filter(chai_varities = selected_chai) # then we are fetching all the stores that sell the selected chai variety
    else:
        form = chaiVarityForm() # if the request method is not POST then we are creating an empty form instance  
    return render(request, 'pro/chai_store.html' , {'form' : form , 'stores' : stores } )



""" here the request is used to capture all the information about the incoming HTTP request from the user and we are rendering the template 'pro/all_pro.html' and passing the context dictionary which contains all the chai varieties fetched from the database to be displayed in the template."""