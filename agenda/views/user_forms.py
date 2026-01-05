from django.shortcuts import render, redirect
from django.contrib import messages, auth
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from agenda.forms import RegisterUserForm, UpdateUserForm


def register(request):
    form = RegisterUserForm

    if request.method == 'POST':
        form = RegisterUserForm(request.POST,)
        
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuário registrado')

    return render(
        request,
        'agenda/register.html',
        { 'form': form,
          'site_title': 'User Register', },)


@login_required(login_url='agenda:login')
def user_update(request):
    form = UpdateUserForm(instance=request.user)

    if request.method != 'POST':
        return render(
            request,
            'agenda/register.html',
            { 'form': form,
              'site_title': 'Update User', })

    form = UpdateUserForm(data=request.POST, instance=request.user)

    if not form.is_valid():
        return render(
            request,
            'agenda/register.html',
            { 'form': form,
              'site_title': 'Update User', })

    form.save()
    messages.success(request, 'Usuário atualizado')
    return redirect('agenda:user_update')


def login_view(request):
    form = AuthenticationForm(request)

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            auth.login(request, user)
            messages.success(request, 'Usuário logado')
            return redirect('agenda:login')


    return render(
        request,
        'agenda/login.html',
        { 'form': form,
          'site_title': 'User Login' })


@login_required(login_url='agenda:login')
def logout_view(request):
    auth.logout(request)
    return redirect('agenda:login')

