from decimal import Decimal
from datetime import date

from django.contrib.auth.models import Group, User
from django.core.management.base import BaseCommand

from apps.admissions.models import Achievement, Applicant, Application, DocumentSubmission
from apps.references.models import Faculty, Specialty


class Command(BaseCommand):
    help = 'Seeds demo data for the admission committee application.'

    def handle(self, *args, **options):
        admin_group, _ = Group.objects.get_or_create(name='Администратор')
        secretary_group, _ = Group.objects.get_or_create(name='Секретарь приемной комиссии')

        admin_user, created = User.objects.get_or_create(username='admin_demo', defaults={
            'first_name': 'Демо',
            'last_name': 'Администратор',
            'is_staff': True,
            'is_superuser': True,
            'email': 'admin_demo@example.com',
        })
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.set_password('AdminDemo123')
        admin_user.save()
        admin_user.groups.add(admin_group)

        secretary_user, _ = User.objects.get_or_create(username='secretary_demo', defaults={
            'first_name': 'Демо',
            'last_name': 'Секретарь',
            'is_staff': True,
            'email': 'secretary_demo@example.com',
        })
        secretary_user.is_staff = True
        secretary_user.set_password('SecretaryDemo123')
        secretary_user.save()
        secretary_user.groups.add(secretary_group)

        faculty_specs = {
            'CYBER': {
                'name': 'Учебное отделение «Кибер»',
                'description': 'Информационная безопасность и сетевые технологии.',
                'specialties': [
                    ('10.02.05', 'Обеспечение информационной безопасности автоматизированных систем', 'Техник по защите информации', 'full_time', Decimal('3.10'), 25, 10),
                    ('09.02.06', 'Сетевое и системное администрирование', 'Сетевой и системный администратор', 'full_time', Decimal('3.10'), 25, 10),
                ],
            },
            'DIGITAL': {
                'name': 'Учебное отделение «Диджитал»',
                'description': 'Разработка программного обеспечения и цифровые технологии.',
                'specialties': [
                    ('09.02.07', 'Информационные системы и программирование', 'Программист', 'full_time', Decimal('3.10'), 50, 20),
                    ('09.02.01', 'Компьютерные системы и комплексы', 'Специалист по компьютерным системам', 'full_time', Decimal('3.10'), 25, 10),
                ],
            },
            'DATAHUB': {
                'name': 'Учебное отделение «Датахаб»',
                'description': 'Информатика, данные и современные цифровые сервисы.',
                'specialties': [
                    ('09.02.02', 'Компьютерные сети', 'Техник по компьютерным сетям', 'full_time', Decimal('3.10'), 20, 10),
                    ('25.02.08', 'Эксплуатация беспилотных авиационных систем', 'Оператор беспилотных авиационных систем', 'full_time', Decimal('3.10'), 20, 10),
                ],
            },
            'TECHNO': {
                'name': 'Учебное отделение «Техно»',
                'description': 'Робототехника, радиоэлектроника и автомобильное направление.',
                'specialties': [
                    ('15.02.11', 'Техническая эксплуатация и обслуживание роботизированного производства', 'Техник', 'full_time', Decimal('3.10'), 20, 10),
                    ('23.02.07', 'Техническое обслуживание и ремонт двигателей, систем и агрегатов автомобилей', 'Специалист', 'full_time', Decimal('3.10'), 25, 10),
                    ('11.02.01', 'Радиоаппаратостроение', 'Техник', 'full_time', Decimal('3.10'), 20, 10),
                ],
            },
            'ARTTECH': {
                'name': 'Учебное отделение «АртТех»',
                'description': 'Творческие и прикладные специальности.',
                'specialties': [
                    ('54.02.08', 'Техника и искусство фотографии', 'Фототехник', 'full_time', Decimal('3.10'), 20, 10),
                ],
            },
            'MOSSOVET': {
                'name': 'Учебное отделение «Моссовет»',
                'description': 'Базовое учебное подразделение колледжа.',
                'specialties': [
                    ('11.02.17', 'Разработка электронных устройств и систем', 'Техник', 'full_time', Decimal('3.10'), 20, 10),
                ],
            },
        }

        specialties = {}
        for code, payload in faculty_specs.items():
            faculty, _ = Faculty.objects.get_or_create(
                code=code,
                defaults={
                    'name': payload['name'],
                    'description': payload['description'],
                    'is_active': True,
                },
            )
            for specialty_code, name, qualification, study_form, duration, seats_budget, seats_paid in payload['specialties']:
                specialty, _ = Specialty.objects.get_or_create(
                    code=specialty_code,
                    defaults={
                        'faculty': faculty,
                        'name': name,
                        'qualification': qualification,
                        'study_form': study_form,
                        'duration_years': duration,
                        'seats_budget': seats_budget,
                        'seats_paid': seats_paid,
                        'is_active': True,
                    },
                )
                specialties[specialty_code] = specialty

        applicant_1, _ = Applicant.objects.get_or_create(
            last_name='Иванов',
            first_name='Артем',
            middle_name='Сергеевич',
            defaults={
                'birth_date': date(2008, 5, 14),
                'phone': '+7 999 100-10-10',
                'email': 'ivanov@example.com',
                'address': 'Москва, ул. Первомайская, д. 1',
                'passport_series': '4512',
                'passport_number': '123456',
                'education_institution': 'ГБОУ Школа № 1000',
                'education_year': 2026,
            },
        )
        application_1, _ = Application.objects.get_or_create(
            applicant=applicant_1,
            specialty=specialties['09.02.07'],
            defaults={
                'submitted_at': date.today(),
                'study_basis': Application.StudyBasis.BUDGET,
                'gpa': Decimal('4.80'),
                'status': Application.Status.RECOMMENDED,
                'recommendation_note': 'Высокий итоговый показатель, полный комплект документов.',
            },
        )

        applicant_2, _ = Applicant.objects.get_or_create(
            last_name='Петрова',
            first_name='Мария',
            middle_name='Андреевна',
            defaults={
                'birth_date': date(2008, 8, 21),
                'phone': '+7 999 200-20-20',
                'email': 'petrova@example.com',
                'address': 'Москва, ул. Щелковская, д. 7',
                'passport_series': '4513',
                'passport_number': '654321',
                'education_institution': 'ГБОУ Школа № 1500',
                'education_year': 2026,
            },
        )
        application_2, _ = Application.objects.get_or_create(
            applicant=applicant_2,
            specialty=specialties['10.02.05'],
            defaults={
                'submitted_at': date.today(),
                'study_basis': Application.StudyBasis.BUDGET,
                'gpa': Decimal('4.60'),
                'status': Application.Status.ALLOWED,
                'recommendation_note': 'Кандидат допущен к рассмотрению.',
            },
        )

        applicant_3, _ = Applicant.objects.get_or_create(
            last_name='Смирнов',
            first_name='Илья',
            middle_name='Олегович',
            defaults={
                'birth_date': date(2008, 3, 3),
                'phone': '+7 999 300-30-30',
                'email': 'smirnov@example.com',
                'address': 'Москва, ул. Измайловская, д. 15',
                'passport_series': '4514',
                'passport_number': '112233',
                'education_institution': 'ГБОУ Школа № 2000',
                'education_year': 2026,
            },
        )
        application_3, _ = Application.objects.get_or_create(
            applicant=applicant_3,
            specialty=specialties['54.02.08'],
            defaults={
                'submitted_at': date.today(),
                'study_basis': Application.StudyBasis.PAID,
                'gpa': Decimal('4.20'),
                'status': Application.Status.REVIEW,
                'recommendation_note': 'Творческое направление, ожидается проверка достижений.',
            },
        )

        for application in [application_1, application_2, application_3]:
            for document_type in [
                DocumentSubmission.DocumentType.APPLICATION,
                DocumentSubmission.DocumentType.PASSPORT,
                DocumentSubmission.DocumentType.CERTIFICATE,
                DocumentSubmission.DocumentType.SNILS,
                DocumentSubmission.DocumentType.CONSENT,
            ]:
                DocumentSubmission.objects.get_or_create(
                    application=application,
                    document_type=document_type,
                    defaults={'is_submitted': True},
                )

        Achievement.objects.get_or_create(
            application=application_1,
            title='Победитель городской олимпиады по информатике',
            defaults={
                'achievement_type': Achievement.AchievementType.OLYMPIAD,
                'points': Decimal('1.50'),
                'note': 'Подтверждено дипломом.',
            },
        )
        Achievement.objects.get_or_create(
            application=application_1,
            title='Волонтерская книжка',
            defaults={
                'achievement_type': Achievement.AchievementType.VOLUNTEER,
                'points': Decimal('0.50'),
                'note': 'Подтверждено справкой.',
            },
        )
        Achievement.objects.get_or_create(
            application=application_2,
            title='Призер конкурса по кибербезопасности',
            defaults={
                'achievement_type': Achievement.AchievementType.CONTEST,
                'points': Decimal('1.20'),
                'note': 'Подтверждено сертификатом.',
            },
        )
        Achievement.objects.get_or_create(
            application=application_3,
            title='Победитель творческого конкурса',
            defaults={
                'achievement_type': Achievement.AchievementType.CREATIVE,
                'points': Decimal('1.00'),
                'note': 'Подтверждено дипломом.',
            },
        )

        application_1.refresh_total_score(save=True)
        application_2.refresh_total_score(save=True)
        application_3.refresh_total_score(save=True)

        self.stdout.write(self.style.SUCCESS('Демонстрационные данные успешно добавлены.'))
