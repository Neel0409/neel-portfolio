from django.shortcuts import render
from .models import Project
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings


def home(request):
    featured_projects = Project.objects.filter(
        featured=True
    ).order_by('-created_at')[:3]

    return render(
        request,
        'portfolio/index.html',
        {'featured_projects': featured_projects}
    )


def about(request):
    return render(request, 'portfolio/about.html')


def projects(request):
    all_projects = Project.objects.all().order_by('-created_at')

    return render(
        request,
        'portfolio/projects.html',
        {'projects': all_projects}
    )



def contact(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        full_message = f"""
        Name: {name}
        Email: {email}

        Message:
        {message}
        """

        send_mail(
            subject,
            full_message,
            settings.EMAIL_HOST_USER,
            [settings.EMAIL_HOST_USER],
            fail_silently=False,
        )

        messages.success(request, 'Your message has been sent successfully!')

    return render(request, 'portfolio/contact.html')

