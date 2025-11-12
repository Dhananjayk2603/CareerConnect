from django.urls import path
from candidate import views
urlpatterns = [
     path('candash/',views.candidateHome,name='candash'),
     path('',views.candidateHome,name='dash'),
     path('applyjob/<int:id>/',views.applyJob,name='applyjob'),
     path('applylist/',views.myjoblist,name='mylist'),
     path('cansetting/',views.cansetting,name='cansetting'),
     path('canquestion/',views.canquestion,name='canquestion'),
     path('canquestionanswerpage/',views.canquestionanswerpage,name='canquestionanswerpage'),
     path('delapplyedjob/',views.delapplyedjob,name='delapplyedjob'),
]
