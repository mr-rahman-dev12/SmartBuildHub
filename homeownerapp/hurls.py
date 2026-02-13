from django.urls import path
from . import views

urlpatterns = [
    path('homeownerdash/',views.homeowenerdash,name='homeownerdash'),
    path('homeownerlogout/',views.homeownerlogout,name='homeownerlogout'),
    path('homeownerchpassword/',views.homeownerchpassword,name='homeownerchpassword'),
    path('homeownerprofile/',views.homeownerprofile,name='homeownerprofile'),
    path('homeowneredit/',views.homeowneredit,name='homeowneredit'),
    path('addproject/',views.addproject,name='addproject'),
    path('homeownerviewprojects/',views.homeownerviewprojects,name='homeownerviewprojects'),
    path('homeownerrunningprojects/',views.homeownerrunningprojects,name='homeownerrunningprojects'),
    path('homeownerviewapplications/<id>',views.homeownerviewapplications,name='homeownerviewapplications'),
    path('rejectapp/<id>',views.rejectapp,name='rejectapp'),
    path('approveapp/<id>',views.approveapp,name='approveapp'),
    path('viewupdates/<id>',views.viewupdates,name='viewupdates'),
    path('homeownercompletedprojects/',views.homeownercompletedprojects,name='homeownercompletedprojects')
]