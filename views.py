from django.shortcuts import render, redirect
from .models import Register

def register(request):
    if request.method == "POST":
        mail = request.POST.get('mail')
        address = request.POST.get('address')
        username = request.POST.get('username')
        password = request.POST.get('password')

        Register.objects.create(
            mail=mail,
            address=address,
            username=username,
            password=password
        )

        return redirect('/login/')

    return render(request, 'register.html')


def login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = Register.objects.filter(
            username=username,
            password=password
        ).first()

        if user:
            return redirect('/approved/')

    return render(request, 'login.html')


def success(request):
    return render(request, 'success.html')
def pending(request):
    data = Register.objects.filter(status="pending")
    return render(request, 'pendinglist.html', {'data': data})
def approve(request, id):
    user = Register.objects.get(id=id)
    user.status = "approved"
    user.save()
    return redirect('/pending/')
def approved(request):
    data = Register.objects.filter(status="approved")
    return render(request, 'approvedlist.html', {'data': data})
def edit(request, id):
    user = Register.objects.get(id=id)

    if request.method == "POST":
        user.mail = request.POST.get('mail')
        user.address = request.POST.get('address')
        user.username = request.POST.get('username')
        user.password = request.POST.get('password')
        user.save()
        return redirect('/approved/')

    return render(request, 'edit.html', {'user': user})
def delete(request, id):
    user = Register.objects.get(id=id)
    user.delete()
    return redirect('/approved/')