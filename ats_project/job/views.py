from django.shortcuts import render, get_object_or_404, redirect
from .models import Job, Application
from .forms import ApplicationForm
from django.contrib.auth.decorators import login_required  # use for recruiter access
from django.contrib.auth import logout
from django.utils.text import slugify
from .forms import JobForm


def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

def job_detail(request, slug):
    job = get_object_or_404(Job, slug=slug)
    form = ApplicationForm()
    if request.method == 'POST':
        form = ApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            app = form.save(commit=False)
            app.job = job
            app.save()
            return redirect('jobs:apply_success')
    return render(request, 'jobs/job_detail.html', {'job': job, 'form': form})

def apply_success(request):
    return render(request, 'jobs/apply_success.html')

def logout_view(request):
    """Log out recruiter and send to job list."""
    logout(request)
    return redirect('jobs:job_list')

# Recruiter dashboard - requires login; for quick demo you can restrict via @login_required
@login_required
def dashboard(request):
    jobs = Job.objects.filter(recruiter=request.user)
    applications = Application.objects.select_related('job').filter(job__recruiter=request.user).order_by('-applied_at')
    q = request.GET.get('q')
    if q:
        applications = applications.filter(name__icontains=q)  # simple search
    return render(request, 'jobs/recruiter_dashboard.html', {'jobs': jobs, 'applications': applications})

@login_required
def application_detail(request, pk):
    app = get_object_or_404(Application, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Application._meta.get_field('status').choices):
            app.status = new_status
            app.save()
    return render(request, 'jobs/application_detail.html', {'app': app, 'status_choices': Application._meta.get_field('status').choices})

@login_required
def create_job(request):
    if request.method == "POST":
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user   # only if your Job model has recruiter field
            job.slug = slugify(job.title)  # generates slug
            job.save()
            return redirect("jobs:job_list")
    else:
        form = JobForm()

    return render(request, "jobs/create_job.html", {"form": form})


@login_required
def update_job(request, pk):
    job = get_object_or_404(Job, pk=pk, recruiter=request.user)
    form = JobForm(request.POST or None, instance=job)

    if form.is_valid():
        form.save()
        return redirect("jobs:job_list")

    return render(request, "jobs/job_form.html", {"form": form})

@login_required
def delete_job(request, pk):
    job = get_object_or_404(Job, pk=pk, recruiter=request.user)
    if request.method == "POST":
        job.delete()
        return redirect("jobs:job_list")

    return render(request, "jobs/job_confirm_delete.html", {"job": job})
