from django.db import migrations


def update_whatsup_live_url(apps, schema_editor):
    Project = apps.get_model('portfolio', 'Project')

    Project.objects.filter(
        title='WhatsUp - Modern Messaging Application'
    ).update(
        live_url='https://whatsup-noms.netlify.app'
    )


class Migration(migrations.Migration):

    dependencies = [
        ('portfolio', '0002_add_whatsup_project'),
    ]

    operations = [
        migrations.RunPython(
            update_whatsup_live_url,
            migrations.RunPython.noop
        ),
    ]