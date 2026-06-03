
from django.shortcuts import render

def hello_home(request):

    result = ""

    if request.method== 'POST':

        username = request.POST.get('username')

        result ="Hello " + username

    return render(request,'home.html',{'result':result})