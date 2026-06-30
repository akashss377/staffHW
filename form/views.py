from django.shortcuts import render
from .forms import details
from .models import Staff
def customer(request):
    if request.method == 'POST':
        form = details(request.POST)
        if form.is_valid():
            form.save()
            datas = Staff.objects.all()
            return render(request,'result.html', {
                'datas':datas
            })
    else:
     form = details()
     return render(request,'index.html',{'form':form}) 
 
def allDetails(request):
    customer = Staff.objects.all().order_by('name')
    return render(request,'details.html',{
        'customer':customer
    })
def filter(request):
    datas = Staff.objects.filter(email__icontains='@example.com').values()
    return render(request,'filter.html',{
        'datas':datas
    }) 
def fullDetails(request):
    datas = Staff.objects.all()
    return render(request,'full.html',{
        'datas':datas
    })   
        
            
