from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0006_alter_ensemblemember_options_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='ensemblemember',
            name='photo_hero',
            field=models.ImageField(blank=True, upload_to='members/', verbose_name='Фото для страницы участника (фон сверху)'),
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='preview_image',
            field=models.ImageField(blank=True, upload_to='doc_previews/', verbose_name='Обложка'),
        ),
        migrations.AlterField(
            model_name='ensemblemember',
            name='photo',
            field=models.ImageField(blank=True, upload_to='members/', verbose_name='Главное фото (для карточки на странице участников)'),
        ),
    ]
