from decimal import Decimal

from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        ('references', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Applicant',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('last_name', models.CharField(max_length=100, verbose_name='Фамилия')),
                ('first_name', models.CharField(max_length=100, verbose_name='Имя')),
                ('middle_name', models.CharField(blank=True, max_length=100, verbose_name='Отчество')),
                ('birth_date', models.DateField(verbose_name='Дата рождения')),
                ('phone', models.CharField(max_length=30, verbose_name='Телефон')),
                ('email', models.EmailField(blank=True, max_length=254, verbose_name='Email')),
                ('address', models.CharField(blank=True, max_length=255, verbose_name='Адрес')),
                ('passport_series', models.CharField(blank=True, max_length=10, verbose_name='Серия паспорта')),
                ('passport_number', models.CharField(blank=True, max_length=20, verbose_name='Номер паспорта')),
                ('education_institution', models.CharField(blank=True, max_length=255, verbose_name='Образовательная организация')),
                ('education_year', models.PositiveIntegerField(blank=True, null=True, verbose_name='Год окончания')),
                ('notes', models.TextField(blank=True, verbose_name='Примечание')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'verbose_name': 'Абитуриент',
                'verbose_name_plural': 'Абитуриенты',
                'ordering': ['last_name', 'first_name', 'middle_name'],
            },
        ),
        migrations.CreateModel(
            name='Application',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('submitted_at', models.DateField(verbose_name='Дата подачи')),
                ('study_basis', models.CharField(choices=[('budget', 'Бюджет'), ('paid', 'Платное')], default='budget', max_length=20, verbose_name='Основа обучения')),
                ('gpa', models.DecimalField(decimal_places=2, default=0, max_digits=4, verbose_name='Средний балл аттестата')),
                ('total_score', models.DecimalField(decimal_places=2, default=0, max_digits=5, verbose_name='Итоговый показатель')),
                ('status', models.CharField(choices=[('new', 'Новое'), ('accepted', 'Принято'), ('review', 'На проверке'), ('incomplete', 'Документы неполные'), ('allowed', 'Допущено к рассмотрению'), ('recommended', 'Рекомендован к зачислению'), ('rejected', 'Отклонено')], default='new', max_length=20, verbose_name='Статус')),
                ('recommendation_note', models.TextField(blank=True, verbose_name='Комментарий к решению')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('applicant', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='applications', to='admissions.applicant', verbose_name='Абитуриент')),
                ('specialty', models.ForeignKey(on_delete=models.deletion.PROTECT, related_name='applications', to='references.specialty', verbose_name='Специальность')),
            ],
            options={
                'verbose_name': 'Заявление',
                'verbose_name_plural': 'Заявления',
                'ordering': ['-submitted_at', '-total_score', 'applicant__last_name'],
                'unique_together': {('applicant', 'specialty')},
            },
        ),
        migrations.CreateModel(
            name='DocumentSubmission',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('document_type', models.CharField(choices=[('application', 'Заявление'), ('passport', 'Паспорт'), ('certificate', 'Аттестат'), ('photo', 'Фотографии'), ('snils', 'СНИЛС'), ('consent', 'Согласие на обработку данных'), ('other', 'Иной документ')], max_length=20, verbose_name='Тип документа')),
                ('is_submitted', models.BooleanField(default=True, verbose_name='Предоставлен')),
                ('note', models.CharField(blank=True, max_length=255, verbose_name='Примечание')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('application', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='documents', to='admissions.application', verbose_name='Заявление')),
            ],
            options={
                'verbose_name': 'Документ',
                'verbose_name_plural': 'Документы',
                'ordering': ['document_type'],
            },
        ),
        migrations.CreateModel(
            name='Achievement',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255, verbose_name='Название достижения')),
                ('achievement_type', models.CharField(choices=[('olympiad', 'Олимпиада'), ('contest', 'Конкурс'), ('volunteer', 'Волонтерство'), ('sport', 'Спортивное достижение'), ('creative', 'Творческое достижение'), ('other', 'Иное')], default='other', max_length=20, verbose_name='Тип достижения')),
                ('points', models.DecimalField(decimal_places=2, default=0, max_digits=4, verbose_name='Баллы')),
                ('note', models.CharField(blank=True, max_length=255, verbose_name='Примечание')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('application', models.ForeignKey(on_delete=models.deletion.CASCADE, related_name='achievements', to='admissions.application', verbose_name='Заявление')),
            ],
            options={
                'verbose_name': 'Достижение',
                'verbose_name_plural': 'Достижения',
                'ordering': ['-points', 'title'],
            },
        ),
    ]
