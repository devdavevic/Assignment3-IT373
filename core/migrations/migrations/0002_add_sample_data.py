from django.db import migrations

def add_sample_announcements(apps, schema_editor):
    Announcement = apps.get_model("core", "Announcement")
    Announcement.objects.create(
        title="Welcome Announcement",
        content="This is the very first announcement created automatically!"
    )
    Announcement.objects.create(
        title="Site Update",
        content="We just added a new announcements page. Click to read more details."
    )
    Announcement.objects.create(
        title="Event Reminder",
        content="Don’t forget about the upcoming event next week. Stay tuned!"
    )

class Migration(migrations.Migration):

    dependencies = [
        ("core", "0001_initial"),  # your initial migration
    ]

    operations = [
        migrations.RunPython(add_sample_announcements),
    ]
