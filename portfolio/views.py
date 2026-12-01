
from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from .models import Project
import logging
import resend

logger = logging.getLogger(__name__)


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

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if not all([name, email, subject, message]):
            messages.error(
                request,
                "Please fill in all fields."
            )
            return redirect('contact')

        full_message = f"""
New Portfolio Contact Message

Name: {name}
Email: {email}

Message:
{message}
"""

        try:
            resend.api_key = settings.RESEND_API_KEY

            resend.Emails.send({
                "from": settings.RESEND_FROM_EMAIL,
                "to": [settings.CONTACT_RECEIVER_EMAIL],
                "subject": subject,
                "text": full_message,
                "reply_to": email,
            })

            messages.success(
                request,
                "Your message has been sent successfully! I'll get back to you soon."
            )

        except Exception:
            logger.exception("Resend contact email failed")

            messages.error(
                request,
                "Sorry! Your message could not be sent. Please try again later."
            )

        return redirect('contact')

    return render(request, 'portfolio/contact.html')
