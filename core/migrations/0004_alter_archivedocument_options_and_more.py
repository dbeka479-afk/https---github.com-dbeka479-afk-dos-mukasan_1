from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_alter_archivedocument_options_and_more'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='archivedocument',
            options={'ordering': ['-year', '-pub_date', '-created_at'], 'verbose_name': 'Документ', 'verbose_name_plural': 'Архивные документы'},
        ),
        migrations.AddField(
            model_name='archivedocument',
            name='pub_date',
            field=models.DateField(blank=True, help_text='Например: 1969-03-16 (год-месяц-день). Если дата неизвестна — оставьте пустым.', null=True, verbose_name='Точная дата публикации'),
        ),
        migrations.AlterField(
            model_name='archivedocument',
            name='year',
            field=models.IntegerField(blank=True, help_text='Заполняется автоматически из даты. Или введите вручную если дата неизвестна.', null=True, verbose_name='Год документа'),
        ),
    ]
