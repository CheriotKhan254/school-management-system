from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages

from student_management_app.EmailBackEnd import EmailBackEnd

# Create your views here.
def showDemoPage(request):
    return render(request, "demo.html")

def ShowLoginPage(request):
    return render(request, "login.html")  # Ensure this matches the template name


def doLogin(request):
    if request.method == "POST":
        # Handle login logic here
        user = authenticate(request, username=request.POST.get("email"), password=request.POST.get("password"))
        if user != None:
            login(request, user)
            if user.user_type == "1":   # Admin
                return HttpResponseRedirect("/admin_home")
            elif user.user_type == "2": # Staff
                return HttpResponseRedirect("/staff_home")
            else:                       # Student
                return HttpResponseRedirect("/student_home")
        else:
            messages.error(request, "Invalid Credentials")
            return HttpResponseRedirect("/")
    else:
        return HttpResponse("<h2>Method Not Allowed</h2>")
        
def GetUserDetails(request):
    if request.user != None:
        return HttpResponse("User : "+request.user.email+" User Type : "+str(request.user.user_type))
    else:
        return HttpResponse("Please Login First")
    
def Logout_user(request):
    logout(request)
    return HttpResponseRedirect("/")