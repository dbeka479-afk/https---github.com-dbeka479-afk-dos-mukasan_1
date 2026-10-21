from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0011_remove_newsphoto_news_delete_news_delete_newsphoto'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='song',
            name='album',
        ),
        migrations.RemoveField(
            model_name='albumphoto',
            name='album',
        ),
        migrations.AddField(
            model_name='song',
            name='author',
            field=models.CharField(blank=True, max_length=300, verbose_name='Автор(ы) песни'),
        ),
        migrations.DeleteModel(
            name='Album',
        ),
        migrations.DeleteModel(
            name='AlbumPhoto',
        ),
    ]
