import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0017_remove_book_doc_type'),
    ]

    operations = [
        migrations.AddField(
            model_name='archivedocument',
            name='legacy_source_id',
            field=models.PositiveIntegerField(blank=True, null=True, unique=True, verbose_name='ID на старом сайте'),
        ),
        migrations.CreateModel(
            name='HistoryReference',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('chapter', models.CharField(max_length=60, verbose_name='Страница истории')),
                ('section', models.CharField(blank=True, max_length=20, verbose_name='Подраздел')),
                ('source_url', models.URLField(blank=True, verbose_name='Исходная ссылка')),
                ('order', models.PositiveIntegerField(default=0, verbose_name='Порядок')),
                ('document', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='history_references', to='core.archivedocument', verbose_name='Материал архива')),
            ],
            options={
                'verbose_name': 'Источник раздела истории',
                'verbose_name_plural': 'Источники разделов истории',
                'ordering': ['order', 'pk'],
                'constraints': [models.UniqueConstraint(fields=('chapter', 'section', 'document'), name='unique_history_reference')],
            },
        ),
    ]
