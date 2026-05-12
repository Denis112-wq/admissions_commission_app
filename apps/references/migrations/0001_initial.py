from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='Faculty',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=200, verbose_name='Название подразделения')),
                ('code', models.CharField(max_length=20, unique=True, verbose_name='Код подразделения')),
                ('description', models.TextField(blank=True, verbose_name='Описание')),
                ('is_active', models.BooleanField(default=True, verbose_name='Активно')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'verbose_name': 'Подразделение',
                'verbose_name_plural': 'Подразделения',
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='Specialty',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('code', models.CharField(max_length=20, unique=True, verbose_name='Код специальности')),
                ('name', models.CharField(max_length=255, verbose_name='Название специальности')),
                ('qualification', models.CharField(blank=True, max_length=255, verbose_name='Квалификация')),
                ('study_form', models.CharField(choices=[('full_time', 'Очная'), ('part_time', 'Заочная'), ('evening', 'Очно-заочная')], default='full_time', max_length=20, verbose_name='Форма обучения')),
                ('duration_years', models.DecimalField(decimal_places=1, default=3.9, max_digits=4, verbose_name='Срок обучения, лет')),
                ('seats_budget', models.PositiveIntegerField(default=0, verbose_name='Бюджетные места')),
                ('seats_paid', models.PositiveIntegerField(default=0, verbose_name='Платные места')),
                ('is_active', models.BooleanField(default=True, verbose_name='Активна')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('faculty', models.ForeignKey(on_delete=models.deletion.PROTECT, related_name='specialties', to='references.faculty', verbose_name='Подразделение')),
            ],
            options={
                'verbose_name': 'Специальность',
                'verbose_name_plural': 'Специальности',
                'ordering': ['code', 'name'],
            },
        ),
    ]
