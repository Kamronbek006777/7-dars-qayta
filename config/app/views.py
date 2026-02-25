from django.shortcuts import render
from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpRequest,HttpResponse
# Create your views here.
from .forms import *
from .models import *

def home(request):

    context = {
        "categories":Category.objects.all(),
        "mechanics":Mechanic.objects.all(),
        "services":Service.objects.all()
    }

    return render(request,"app/index.html",context)


def service_by_category(request,category_id):
    service = Service.objects.filter(category_id=category_id)
    category = Category.objects.all()

    context = {
        "categories":category,
        "services":service
    }

    return render(request,"app/index.html",context)


def service_by_mechanic(request,mechanic_id):
    service = Service.objects.filter(mechanic_id=mechanic_id)
    mechanic = Mechanic.objects.all()

    context = {
        "mechanics":mechanic,
        "services":service
    }

    return render(request,"app/index.html",context)


def service_detail(request,service_id):
    service = Service.objects.get(id=service_id)

    context = {
        "services":service
    }

    return render(request,"app/detail.html",context)


def create_category(request: HttpRequest):
    if request.method == 'POST':
        form = CategoryForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            service = form.save()
            return redirect('category_crt')

    context = {
        "form": CategoryForm()
    }
    return render(request, "app/create_items.html", context)

def create_mechanic(request: HttpRequest):
    if request.method == 'POST':
        form = MechanicForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            new = form.save()
            return redirect('mechanic_crt')

    context = {
        "form": MechanicForm()
    }
    return render(request, "app/create_items.html", context)

def create_service(request: HttpRequest):
    if request.method == 'POST':
        form = ServiceForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            new = form.save()
            return redirect('service_crt')

    context = {
        "form": ServiceForm()
    }
    return render(request, "app/create_items.html", context)

