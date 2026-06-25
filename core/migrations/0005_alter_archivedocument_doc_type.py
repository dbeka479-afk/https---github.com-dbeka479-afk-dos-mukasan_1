from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_alter_archivedocument_options_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='archivedocument',
            name='doc_type',
            field=models.CharField(
                choices=[
                    ('article', 'Статья'),
                    ('newspaper', 'Газетная статья'),
                    ('certificate', 'Награды'),
                ],
                default='article',
                max_length=50,
                verbose_name='Тип',
            ),
        ),
    ]
