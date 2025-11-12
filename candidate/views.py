from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from hr.models import JobPost , CandidateApplications
from candidate.models import MyApplyJobList,QuestionansList
from django.contrib.auth.models import User
from datetime import datetime

# Create your views here.

@login_required
def candidateHome(request):
    jobpost = JobPost.objects.all()
    today_date = datetime.now().date()
    upcoming_records = JobPost.objects.filter(lastDateToApply__gt=today_date)
    print(today_date,upcoming_records) 
    return render(request,'candidate/dashboradh.html',{'jobpost':upcoming_records,'uname':request.user})

@login_required
def applyJob(request, id):
    if request.method == 'POST':
        # Retrieving form data
        name = request.POST.get('name')
        email = request.POST.get('email')
        college = request.POST.get('college')
        passing_year = request.POST.get('passing_year')
        yearOfExperience = request.POST.get('yearOfExperience')
        resume = request.FILES.get('resume')
        
        # Retrieving the job post object
        job = JobPost.objects.get(id=id)
        
        # Checking if the candidate has already applied for this job
        if CandidateApplications.objects.filter(user=request.user, job=job).exists():
            return redirect('candash')  # Redirecting to dashboard if already applied
        
        # Creating and saving a new instance for CandidateApplications model
        candidate_application = CandidateApplications.objects.create(
            user=request.user,
            job=job,
            passingYear=passing_year,
            yearOfExperience=yearOfExperience,
            resume=resume
        )
        
        # Creating and saving a new instance for MyApplyJobList model
        my_apply_job_list = MyApplyJobList.objects.create(
            user=request.user,
            job=candidate_application
        )
        job.applyCount=job.applyCount+1
        job.save()

        
        return redirect('mylist')  # Redirecting to dashboard after successful application submission
    
    # If request method is not POST, render the application form
    return render(request, 'candidate/apply.html')

@login_required
def myjoblist(request):
    joblist = MyApplyJobList.objects.filter(user=request.user)
    print( joblist)
    return render(request,'candidate/myjoblist.html',{'joblist':joblist})


@login_required
def cansetting(request):
    if request.method == 'POST':
        newuser = request.POST.get('newusername')
        newpass = request.POST.get('newpassword')
        if newuser!= None:
           u = User.objects.get(username=request.user)
           u.username=newuser
           u.save()
           
        #print(newuser)
        if newpass!= None:
           u = User.objects.get(username=request.user)
           u.set_password(newpass)
           u.save()
        #print(newpass)

        return render(request,"candidate/cansetting.html",{'uname':request.user})
    return render(request,"candidate/cansetting.html",{'uname':request.user})


@login_required
def delapplyedjob(request):
    if request.method == 'POST':
        apppostid = request.POST.get('applicationid')
        
        delapp = CandidateApplications.objects.get(id=apppostid)
        delapp.delete()
        

    return redirect('mylist')


@login_required
def canquestion(request):
    if request.method == 'POST':
        name = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        question = request.POST.get('question')
        descrption = request.POST.get('descrption')
        questionansList = QuestionansList(Name=name,lastname=lastname,Question=question,QDescription=descrption)
        questionansList.save()
        
        return redirect('canquestionanswerpage')
    return render(request,"candidate/canquestion.html")

@login_required
def canquestionanswerpage(request):
    if request.method == 'POST':
        
        return redirect('canquestion')  
    qobject=QuestionansList.objects.all()
    print(qobject)
    return render(request,"candidate/canquestionanswerpage.html",{'qalist':qobject})


