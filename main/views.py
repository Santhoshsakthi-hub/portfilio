from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Skill, Project, Experience, ContactMessage, SiteSettings


def home_view(request):
    site = SiteSettings.objects.first()

    skills = Skill.objects.all()
    skill_groups = {}
    for skill in skills:
        category = skill.get_category_display()
        if category not in skill_groups:
            skill_groups[category] = []
        skill_groups[category].append(skill)

    default_skills = skills[:6]  # First 6 skills as default display

    projects = Project.objects.all()
    featured = Project.objects.filter(is_featured=True)

    education = Experience.objects.filter(exp_type='education')
    work = Experience.objects.filter(exp_type='work')
    certs = Experience.objects.filter(exp_type='certification')

    return render(request, 'main/portfolio.html', {
        'skills': skills,
        'skill_groups': skill_groups,
        'projects': projects,
        'featured': featured,
        'education': education,
        'work': work,
        'certs': certs,
        'total_projects': projects.count(),
        'total_skills': skills.count(),
        'default_skills': default_skills,
        'site': site,
    })


def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and email and subject and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message,
            )
            messages.success(request, 'Message sent successfully!')
        else:
            messages.error(request, 'Please fill in all fields.')

        return redirect('home')

    return redirect('home')