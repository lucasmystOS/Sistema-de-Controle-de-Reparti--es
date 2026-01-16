from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User
from .forms import UserFormRegister
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
# Create your views here.

def RegisterPage(request):
    form = UserFormRegister()

    if request.method == 'POST':
        form = UserFormRegister(request.POST)
        
        if form.is_valid:

            user = form.save(commit=False)
            user.matricula = user.matricula.upper()
            user.save()

            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Ocorreu um erro durante o registro!')


    context = {
        'form':form,
    }
    return render(request, 'accounts/sing-up.html', context)


def LoginPage(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        matricula = request.POST.get('matricula')
        password = request.POST.get('password')

        try:
            matricula = User.objects.get(matricula=matricula).matricula
        except Exception as e:
            messages.error(request, 'Usuário não existe!')

        user = authenticate(request, matricula=matricula, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Nome de usuário OU senha estão erradas!')

    context = {

    }
   # return render(request, "accounts/sing-in.html", context)


@login_required(login_url='/login/')
def LogoutUser(request):
    logout(request)
    return redirect('home')

def person_list(request):
    # Retrieve all person objects from the database
    #people = Person.objects.all()
    #context = {
    #    "people": people
    #}
    # Pass the data to the template
    #return render(request, 'person_list.html', context)
    pass