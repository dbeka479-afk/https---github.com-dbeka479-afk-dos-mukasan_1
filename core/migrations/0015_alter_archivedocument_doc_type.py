from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0014_remove_ensemblemember_photo_young'),
    ]

    operations = [
        migrations.AlterField(
            model_name='archivedocument',
            name='doc_type',
            field=models.CharField(choices=[('article', 'Статья'), ('newspaper', 'Газетная статья'), ('certificate', 'Награды'), ('book', 'Книга')], default='article', max_length=50, verbose_name='Тип'),
        ),
    ]
