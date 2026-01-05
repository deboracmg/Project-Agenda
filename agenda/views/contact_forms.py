from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from agenda.models import Contact
from agenda.forms import ContactForm
from django.contrib import messages
from django.urls import reverse


@login_required(login_url='agenda:login')
def create(request):
    form_action = reverse('agenda:create')

    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES,)

        context = {'form': form,
                   'form_action': form_action,
                   'site_title': 'New Contact',}
        
        if form.is_valid():
            contact = form.save(commit=False)
            contact.owner = request.user
            contact.save()
            messages.success(request, 'Contato salvo')
            return redirect('agenda:update', contact_id=contact.pk)

        return render(
            request, 
            'agenda/create.html',
            context,)

    context = {'form': ContactForm(),
               'form_action': form_action,
               'site_title': 'New Contact',}

    return render(
        request, 
        'agenda/create.html',
        context,)


@login_required(login_url='agenda:login')
def update(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id, show=True, owner=request.user)
    form_action = reverse('agenda:update', args=(contact_id,))

    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES, instance=contact)

        context = {'form': form,
                   'form_action': form_action,
                   'site_title': 'Update Contact',}
        
        if form.is_valid():
            contact = form.save()
            messages.success(request, 'Contato atualizado')
            return redirect('agenda:update', contact_id=contact.pk)

        return render(
            request, 
            'agenda/create.html',
            context,)

    context = {'form': ContactForm(instance=contact),
               'form_action': form_action,
               'site_title': 'Update Contact',}

    return render(
        request, 
        'agenda/create.html',
        context,)


@login_required(login_url='agenda:login')
def delete(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id, show=True, owner=request.user)
    confirmation = request.POST.get('confirmation', 'no')

    if confirmation == 'yes':
        contact.delete()
        messages.success(request, 'Contato excluído')
        return redirect('agenda:index')

    return render(
        request,
        'agenda/contact.html',
        { 'contact': contact,
          'confirmation': confirmation, })

