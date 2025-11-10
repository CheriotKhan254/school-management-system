"""
URL configuration for student_management_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf.urls.static import static

from django.conf import settings
from student_management_app import HodViews, views



urlpatterns = [
    path('demo/', views.showDemoPage, ),
    path('admin/', admin.site.urls),
    path('', views.ShowLoginPage, ),
    path('get_user_details/', views.GetUserDetails, name='get_user_details'),
    path('logout_user/', views.Logout_user, name='logout'),
    path('dologin/', views.doLogin, name='do_login'),
    path('admin_home', HodViews.admin_home, name='admin_home'),
    path('add_staff/', HodViews.add_staff, name='add_staff'),
    path('add_staff_save/', HodViews.add_staff_save, name='add_staff_save'),
    path('add_subject/', HodViews.add_subject, name='add_subject'),
    path('add_student/', HodViews.add_student, name='add_student'),
    path('add_student_save/', HodViews.add_student_save, name='add_student_save'),
    path('add_course/', HodViews.add_course, name='add_course'),
    path('add_course_save/', HodViews.add_course_save, name='add_course_save'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
