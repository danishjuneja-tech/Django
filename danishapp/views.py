from django.shortcuts import render,HttpResponse
from .models import Contact
def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,'about.html')
def services(request):
    return render(request,'services.html')
def contact(request):
    if request.method =='POST':
        name = request.POST.get('name')
        no = request.POST.get('no')
        message = request.POST.get('message')
        
        contact=Contact(name=name,no=no,message=message)
        contact.save()
    
    all_data = Contact.objects.all()

    return render(request, 'contact.html', {'all_data': all_data})


