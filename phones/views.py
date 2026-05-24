from django.shortcuts import render, redirect
from .models import Phone
from .forms import PhoneForm


def phone_list(request):
    phones = Phone.objects.all()
    return render(request, 'phone_list.html', context={'phones': phones})
    

def phone_create(request):
    phone = PhoneForm(request.POST)
    if request.method == 'POST':
        if phone.is_valid():
            phone.save()
            return redirect('phone_list')
        
    return render(request, 'phone_create.html', context={'phone': phone})


def phone_update(request, pk):
    phone = Phone.objects.filter(pk=pk).first()
    form = PhoneForm(instance=phone)

    if request.method == 'POST':
        form = PhoneForm(request.POST, request.FILES,  instance=phone)
        if form.is_valid():
            form.save()
            return redirect('phone_list', pk=phone  .pk)
        
    return render(request, 'phone_update.html', context={'phone': phone})


    

def phone_delete(request, pk):
    phone = Phone.objects.filter(pk=pk).first()
    if request.method == 'POST':
        phone.delete()
        return redirect('phone_list')
    
    return render(request, 'phone_delete.html', context={'phone': phone})