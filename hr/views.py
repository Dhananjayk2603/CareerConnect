from django.shortcuts import render , redirect
from django.contrib.auth.decorators import login_required
from hr.models import JobPost , CandidateApplications , SelectCandidateJob
from hr.models import Hr
from candidate.models import QuestionansList
from django.contrib.auth import authenticate
from datetime import datetime
from django.db.models import Count
from django.contrib.auth.models import User


#from candidate.models import IsSortList
# Create your views here.

def home(request):
    today_date = datetime.now().date()
    upcoming_records = JobPost.objects.filter(lastDateToApply__gt=today_date)
    print("JI")
    return render(request,"hr/home.html",{'jobposts':upcoming_records})

def cdashaboutus(request):
    return render(request,"hr/aboutuspage.html")

def cdashcontactus(request):
    return render(request,"hr/contactpage.html")



@login_required
def hrHome(request):
    username = request.POST.get('username')
    password = request.POST.get('password')
    user = authenticate(request, username=username, password=password)
    if Hr.objects.filter(user=request.user).exists():
        jobposts = JobPost.objects.filter(user=request.user)
        return render(request,'hr/hrdashbordh.html',{'jobposts':jobposts,'uname':request.user})
    else:
        return redirect('/login')

    

@login_required
def hrCandidateDetails(request,id):
    if JobPost.objects.filter(id=id).exists():
        jobpost = JobPost.objects.get(id=id)
        jobapplys = CandidateApplications.objects.filter(job=jobpost)
        # print(jobapplys)
        selectedCandidate = SelectCandidateJob.objects.filter(job=jobpost)
        print(selectedCandidate)
        return render(request,'hr/candidate.html',{'jobapplys':jobapplys,'jobpost':jobpost,'selectedCandidate':selectedCandidate})
    else:
        return render(request,'hrdash') 

@login_required
def postJobs(request):
    if request.method == 'POST':
        job_title = request.POST.get('job-title')
        address = request.POST.get('address')
        company_name = request.POST.get('company-name')
        salary_low = request.POST.get('salary-low')
        salary_high = request.POST.get('salary-high')
        last_date  = request.POST.get('last-date')
        jobpostedDate = datetime.now().date()

        jobpost = JobPost(user=request.user,title=job_title,address=address,compnayName=company_name,salaryLow=salary_low,salaryHigh=salary_high,lastDateToApply=last_date,jobpostedDate=jobpostedDate)
        jobpost.save()
        msg = "Job Uploaded Successfully.."
        return render(request,'hr/postjob.html',{'msg':msg})
    return render(request,'hr/postjob.html')

def acceptApplication(request):
    if request.method == 'POST':
        candidateid = request.POST.get('candidateid')
        jobpostid = request.POST.get('jobpostid') 
        candidate = CandidateApplications.objects.get(id=candidateid)
        jobpost = JobPost.objects.get(id=jobpostid)
        candidate.status='Selected'
        candidate.save(update_fields=['status'])
        if SelectCandidateJob.objects.filter(candidate=candidate).exists()==False:
            SelectCandidateJob(job=jobpost,candidate=candidate).save()
            #IsSortList(user=candidate.user,job=jobpost).save()
        return redirect('/candidatedetails/'+str(jobpostid)+"/")
    return redirect('hrdash')

def rejectapplication(request):
    if request.method == 'POST':
        candidateid = request.POST.get('candidateid')
        jobpostid = request.POST.get('jobpostid') 
        job = JobPost.objects.get(id=jobpostid)
        job.applyCount=job.applyCount-1
        job.save()
        delapplication=CandidateApplications.objects.get(id=candidateid)
        delapplication.delete()
        return redirect('/candidatedetails/'+str(jobpostid)+"/")
    return redirect('hrdash')

def settingpage(request):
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

        return render(request,"hr/setting.html",{'uname':request.user})
    return render(request,'hr/setting.html',{'huname':request.user})

def deletejobpost(request):
    if request.method == 'POST':
        jobpostid = request.POST.get('jobpostid')
        job = JobPost.objects.get(id=jobpostid)
        job.delete()
 

    return redirect('hrdash')

def qapage(request):
    if request.method == 'POST':
        ans=request.POST['ans']
        ansid=request.POST['qid']
        print(ans)
        print(ansid)
        if ans != "":
            answerobject=QuestionansList.objects.get(id=ansid)
            answerobject.Answer=ans
            answerobject.save()


        
   
      
    qobject=QuestionansList.objects.filter(Answer__isnull=True)
    return render(request,'hr/qapage.html',{'qalist':qobject})

