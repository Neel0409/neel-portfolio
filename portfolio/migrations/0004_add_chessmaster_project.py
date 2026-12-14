from django.db import migrations


def add_chessmaster_project(apps, schema_editor):
    Project = apps.get_model('portfolio', 'Project')

    Project.objects.update_or_create(
        title='CHESSMASTER - Online Chess Game',
        defaults={
            'description': (
                'CHESSMASTER is a feature-rich online chess application '
                'that allows users to play chess against AI or other players. '
                'It includes multiple AI difficulty levels, multiplayer '
                'matchmaking, ELO rating system, leaderboard, game history, '
                'and real-time gameplay. The application provides an '
                'interactive and responsive chess-playing experience.'
            ),
            'technologies': (
                'Python, Django, Django REST Framework, Django Channels, '
                'PostgreSQL, Redis, JavaScript, Bootstrap'
            ),
            'github_url': 'https://github.com/Neel0409/CHESSMASTER',
            'live_url': 'https://chessmaster-rlea.onrender.com/',
            'status': 'completed',
            'featured': True,
        }
    )


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0003_update_whatsup_live_url'),
    ]

    operations = [
        migrations.RunPython(
            add_chessmaster_project,
            migrations.RunPython.noop
        ),
    ]