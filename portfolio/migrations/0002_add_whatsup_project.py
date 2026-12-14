from django.db import migrations


def add_whatsup_project(apps, schema_editor):
    Project = apps.get_model('portfolio', 'Project')

    Project.objects.update_or_create(
        title='WhatsUp - Modern Messaging Application',
        defaults={
            'description': (
                'WhatsUp is a modern WhatsApp-inspired messaging '
                'application built with Django and JavaScript. '
                'It includes user authentication, private messaging, '
                'group chats, contacts, status updates, notifications, '
                'calling features and an AI assistant. '
                'The application provides a responsive interface '
                'for desktop and mobile users.'
            ),
            'technologies': (
                'HTML, CSS, JavaScript, Python, Django, Redis, PostgreSQL'
            ),
            'github_url': 'https://github.com/Neel0409/WhatsUp',
            'live_url': '',
            'status': 'completed',
            'featured': True,
        }
    )


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(
            add_whatsup_project,
            migrations.RunPython.noop
        ),
    ]