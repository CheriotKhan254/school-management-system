

# Create your views here.
import datetime
from email.mime import message
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render

import student_management_app.models



def admin_home(request):
    return render(request, "hod_template/home_content.html")

def add_staff(request):
    return render(request, "hod_template/add_staff_template.html")

def add_staff_save(request):
    if request.method == "POST":
        return HttpResponse("Method Not Allowed")
    else:
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        address = request.POST.get("address")
        try:
             user=CustomUser.objects.create_user(username=username, email=email, password=password, last_name=last_name, first_name=first_name, user_type=2)
             user.staffs.address = address
             user.save()
             message.success(request,"Staff Added Successfully")
             return HttpResponseRedirect("/add_staff")
          
        except:
            message.error(request,"Failed to Add Staff")
            return HttpResponseRedirect("/add_staff")
            
        

def add_subject(request):
    return render(request, "hod_template/add_subject_template.html")

def add_student(request):
    Courses_list = Courses.objects.all()
    return render(request, "hod_template/add_student_template.html", {"Courses_list": Courses_list})


def add_student_save(request):
    if request.method != "POST":
        return HttpResponseRedirect ("Method Not Allowed")
    else:
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        address = request.POST.get("address")
        session_start = request.POST.get("session_start")
        session_end = request.POST.get("session_end")
        course_id = request.POST.get("course_id")
        sex= request.POST.get("sex")
        try:
            user = CustomUser.objects.create_user(username=username, email=email, password=password, last_name=last_name, first_name=first_name, user_type=3)
            user.students.address = address
            course_obj=Courses.objects.get(id=course_id)
            user.students.course_id = course_obj

            start_date=datetime.datetime.strptime(session_start, "%Y-%m-%d")
            end_date=datetime.datetime.strptime(session_end, "%Y-%m-%d")


            user.students.session_start_year = start_date
            user.students.session_end_year = end_date
            user.students.gender = sex
            user.students.profile_pic = "default/student.png"
            user.save()
            message.success(request,"Student Added Successfully")
            return HttpResponseRedirect("/add_student")
        except:
            message.error(request,"Failed to Add Student")
            return HttpResponseRedirect("/add_student")

def add_course(request):
    return render(request, "hod_template/add_course_template.html")
def add_course_save(request):
    if request.method != "POST":
        return HttpResponseRedirect ("Method Not Allowed")
    else:
        course_name = request.POST.get("course_name")
        try:
            course=Courses(course_name=course_name)
            course.save()
            message.success(request,"Course Added Successfully")
            return HttpResponseRedirect("/add_course")
        except:
            message.error(request,"Failed to Add Course")
            return HttpResponseRedirect("/add_course")
