from django.urls import path
from hr import views
urlpatterns = [
    path('',views.home,name='cdash'),
    path('cdashaboutus/',views.cdashaboutus,name='cdashaboutus'),
    path('cdashcontactus/',views.cdashcontactus,name='cdashcontactus'),
    path('hrlogin/',views.hrHome,name='hrdash'),
    path('candidatedetails/<int:id>/',views.hrCandidateDetails,name='candidatedetails'),
    path('postjob/',views.postJobs,name='postjob'),
    path('acceptapplication/',views.acceptApplication,name='acceptapplication'),
    path('rejectapplication/',views.rejectapplication,name='rejectapplication'),
    path('settingpage/',views.settingpage,name="settingpage"),
    path('qapage/',views.qapage,name="qapage"),
    path('deletejobpost/',views.deletejobpost,name="deletejobpost")
     
]
