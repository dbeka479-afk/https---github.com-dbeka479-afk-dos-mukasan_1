from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0012_remove_song_album_remove_albumphoto_album_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='song',
            name='lyrics',
            field=models.TextField(blank=True, help_text='Показывается слушателю в плеере по кнопке с текстом песни', verbose_name='Текст песни'),
        ),
    ]
