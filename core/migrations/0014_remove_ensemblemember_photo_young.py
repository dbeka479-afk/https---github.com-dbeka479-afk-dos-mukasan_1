from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0013_song_lyrics'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='ensemblemember',
            name='photo_young',
        ),
    ]
