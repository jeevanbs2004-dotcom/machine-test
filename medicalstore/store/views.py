from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

def home(request):
    return render(request, 'home.html')


from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def signup_page(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()   
            return redirect('login') 
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})


from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login

def login_page(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('medicine_list')  
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})



from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout

@login_required(login_url='/login/')
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('login')

    context = {
        'user': request.user
    }

    return render(request, 'logout.html', context)


from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from .models import Medicine

@login_required(login_url='/login/')
def add_medicine(request):

    if request.method == 'POST':

        if Medicine.objects.filter(user=request.user).count() >= 5:
            messages.error(request, "You cannot add more than 5 medicines.")
            return redirect('medicine_list')   

        name = request.POST.get('name')
        stock = request.POST.get('stock')

        Medicine.objects.create(
            user=request.user,
            name=name,
            stock=stock
        )

        messages.success(request, "Medicine added successfully.")
        return redirect('medicine_list')

    return render(request, 'add_medicine.html')

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from .models import Medicine

from django.core.paginator import Paginator

@login_required(login_url='/login/')
def medicine_list(request):
    search_query = request.GET.get('search')
    medicines = Medicine.objects.filter(user=request.user)

    if search_query:
        medicines = medicines.filter(name__icontains=search_query)  

    paginator = Paginator(medicines, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'medicine_list.html', {'page_obj': page_obj})



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Medicine

@login_required(login_url='/login/')
def edit_medicine(request, id):
    
    medicine = get_object_or_404(Medicine, id=id, user=request.user)

    if request.method == 'POST':
        medicine.name = request.POST.get('name')
        medicine.stock = request.POST.get('stock')
        medicine.save()  
        return redirect('medicine_list') 


    return render(request, 'edit_medicine.html', {'medicine': medicine})




from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Medicine


@login_required(login_url='/login/')
def delete_medicine(request, id):
    
    medicine = get_object_or_404(Medicine, id=id, user=request.user)
    
    medicine.delete()
    
    return redirect('medicine_list')