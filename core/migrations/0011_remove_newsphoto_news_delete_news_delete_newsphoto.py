from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0010_news_alter_archivedocument_file_and_more'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='newsphoto',
            name='news',
        ),
        migrations.DeleteModel(
            name='News',
        ),
        migrations.DeleteModel(
            name='NewsPhoto',
        ),
    ]
