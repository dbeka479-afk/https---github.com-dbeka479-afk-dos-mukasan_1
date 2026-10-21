import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0005_alter_archivedocument_doc_type'),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='ensemblemember',
            options={'ordering': ['order', 'name'], 'verbose_name': 'Участник', 'verbose_name_plural': 'Участники ансамбля'},
        ),
        migrations.RemoveField(
            model_name='ensemblemember',
            name='bio',
        ),
        migrations.RemoveField(
            model_name='ensemblemember',
            name='birth_year',
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='achievements',
            field=models.TextField(blank=True, help_text='Каждое с новой строки', verbose_name='Награды и звания'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='bio_full',
            field=models.TextField(blank=True, help_text='Подробная биография для отдельной страницы', verbose_name='Полная биография'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='bio_short',
            field=models.TextField(blank=True, help_text='2-3 предложения для отображения в списке', verbose_name='Краткая биография (для карточки)'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='birth_date',
            field=models.DateField(blank=True, null=True, verbose_name='Дата рождения'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='birth_place',
            field=models.CharField(blank=True, max_length=300, verbose_name='Место рождения'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='death_date',
            field=models.DateField(blank=True, help_text='Оставьте пустым если жив', null=True, verbose_name='Дата смерти'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='is_founding',
            field=models.BooleanField(default=False, verbose_name='Основатель ансамбля'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='nickname',
            field=models.CharField(blank=True, max_length=200, verbose_name='Псевдоним / краткое имя'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='photo_young',
            field=models.ImageField(blank=True, upload_to='members/', verbose_name='Фото в молодости (в ансамбле)'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='role_type',
            field=models.CharField(blank=True, choices=[('vocalist', 'Вокалист'), ('guitarist', 'Гитарист'), ('bassist', 'Басист'), ('drummer', 'Ударник'), ('keyboardist', 'Клавишник'), ('multi', 'Мультиинструменталист'), ('other', 'Другое')], default='vocalist', max_length=50, verbose_name='Тип роли'),
        ),
        migrations.AddField(
            model_name='ensemblemember',
            name='years_in_ensemble',
            field=models.CharField(blank=True, help_text='Например: 1967–1985', max_length=100, verbose_name='Годы в ансамбле'),
        ),
        migrations.AlterField(
            model_name='ensemblemember',
            name='is_featured',
            field=models.BooleanField(default=False, verbose_name='Ключевой участник (Досым Сулеев)'),
        ),
        migrations.AlterField(
            model_name='ensemblemember',
            name='name',
            field=models.CharField(max_length=200, verbose_name='Полное имя'),
        ),
        migrations.AlterField(
            model_name='ensemblemember',
            name='order',
            field=models.IntegerField(default=0, verbose_name='Порядок отображения'),
        ),
        migrations.AlterField(
            model_name='ensemblemember',
            name='photo',
            field=models.ImageField(blank=True, upload_to='members/', verbose_name='Главное фото'),
        ),
        migrations.CreateModel(
            name='MemberPhoto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('image', models.ImageField(upload_to='members/gallery/', verbose_name='Фото')),
                ('caption', models.CharField(blank=True, max_length=300, verbose_name='Подпись')),
                ('year', models.IntegerField(blank=True, null=True, verbose_name='Год фото')),
                ('order', models.IntegerField(default=0, verbose_name='Порядок')),
                ('member', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='member_photos', to='core.ensemblemember', verbose_name='Участник')),
            ],
            options={
                'verbose_name': 'Фото участника',
                'verbose_name_plural': 'Фото участника',
                'ordering': ['order', 'year'],
            },
        ),
    ]
