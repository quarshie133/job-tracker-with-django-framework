from django.shortcuts import render
from .models import JobApplications


# Create your views here.
def job_list(request):
    # 1. Get all jobs from the database
    jobs = JobApplications.objects.all()

    # 2. Package them up to send to HTML
    context = {"jobs": jobs}

    # 3. Send them to the template
    return render(request, "tracker/job_list.html", context)
