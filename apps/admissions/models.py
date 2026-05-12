from decimal import Decimal, ROUND_HALF_UP

from django.db import models
from django.db.models import Sum
from django.urls import reverse

from apps.references.models import Specialty


class Applicant(models.Model):
    last_name = models.CharField('Фамилия', max_length=100)
    first_name = models.CharField('Имя', max_length=100)
    middle_name = models.CharField('Отчество', max_length=100, blank=True)
    birth_date = models.DateField('Дата рождения')
    phone = models.CharField('Телефон', max_length=30)
    email = models.EmailField('Email', blank=True)
    address = models.CharField('Адрес', max_length=255, blank=True)
    passport_series = models.CharField('Серия паспорта', max_length=10, blank=True)
    passport_number = models.CharField('Номер паспорта', max_length=20, blank=True)
    education_institution = models.CharField('Образовательная организация', max_length=255, blank=True)
    education_year = models.PositiveIntegerField('Год окончания', null=True, blank=True)
    notes = models.TextField('Примечание', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['last_name', 'first_name', 'middle_name']
        verbose_name = 'Абитуриент'
        verbose_name_plural = 'Абитуриенты'

    def __str__(self):
        return self.full_name

    @property
    def full_name(self):
        parts = [self.last_name, self.first_name, self.middle_name]
        return ' '.join(part for part in parts if part)

    def get_absolute_url(self):
        return reverse('admissions:applicant_detail', kwargs={'pk': self.pk})


class Application(models.Model):
    class StudyBasis(models.TextChoices):
        BUDGET = 'budget', 'Бюджет'
        PAID = 'paid', 'Платное'

    class Status(models.TextChoices):
        NEW = 'new', 'Новое'
        ACCEPTED = 'accepted', 'Принято'
        REVIEW = 'review', 'На проверке'
        INCOMPLETE = 'incomplete', 'Документы неполные'
        ALLOWED = 'allowed', 'Допущено к рассмотрению'
        RECOMMENDED = 'recommended', 'Рекомендован к зачислению'
        REJECTED = 'rejected', 'Отклонено'

    applicant = models.ForeignKey(Applicant, on_delete=models.CASCADE, related_name='applications', verbose_name='Абитуриент')
    specialty = models.ForeignKey(Specialty, on_delete=models.PROTECT, related_name='applications', verbose_name='Специальность')
    submitted_at = models.DateField('Дата подачи')
    study_basis = models.CharField('Основа обучения', max_length=20, choices=StudyBasis.choices, default=StudyBasis.BUDGET)
    gpa = models.DecimalField('Средний балл аттестата', max_digits=4, decimal_places=2, default=0)
    total_score = models.DecimalField('Итоговый показатель', max_digits=5, decimal_places=2, default=0)
    status = models.CharField('Статус', max_length=20, choices=Status.choices, default=Status.NEW)
    recommendation_note = models.TextField('Комментарий к решению', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-submitted_at', '-total_score', 'applicant__last_name']
        verbose_name = 'Заявление'
        verbose_name_plural = 'Заявления'
        unique_together = ('applicant', 'specialty')

    def __str__(self):
        return f'Заявление #{self.pk} - {self.applicant.full_name}'

    def get_absolute_url(self):
        return reverse('admissions:application_detail', kwargs={'pk': self.pk})

    @property
    def achievement_points(self):
        achievements_sum = self.achievements.aggregate(total=Sum('points'))['total'] or Decimal('0.00')
        return Decimal(achievements_sum).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    def calculate_total_score(self):
        achievements_sum = self.achievements.aggregate(total=Sum('points'))['total'] or Decimal('0.00')
        gpa = self.gpa or Decimal('0.00')
        total = Decimal(gpa) + Decimal(achievements_sum)
        return total.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    def refresh_total_score(self, save=True):
        self.total_score = self.calculate_total_score() if self.pk else Decimal(self.gpa or 0).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        if save:
            self.save(update_fields=['total_score', 'updated_at'])
        return self.total_score

    def save(self, *args, **kwargs):
        if self.pk:
            self.total_score = self.calculate_total_score()
        else:
            self.total_score = Decimal(self.gpa or 0).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        super().save(*args, **kwargs)


class DocumentSubmission(models.Model):
    class DocumentType(models.TextChoices):
        APPLICATION = 'application', 'Заявление'
        PASSPORT = 'passport', 'Паспорт'
        CERTIFICATE = 'certificate', 'Аттестат'
        PHOTO = 'photo', 'Фотографии'
        SNILS = 'snils', 'СНИЛС'
        CONSENT = 'consent', 'Согласие на обработку данных'
        OTHER = 'other', 'Иной документ'

    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='documents', verbose_name='Заявление')
    document_type = models.CharField('Тип документа', max_length=20, choices=DocumentType.choices)
    is_submitted = models.BooleanField('Предоставлен', default=True)
    note = models.CharField('Примечание', max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['document_type']
        verbose_name = 'Документ'
        verbose_name_plural = 'Документы'

    def __str__(self):
        return f'{self.get_document_type_display()} - {self.application}'


class Achievement(models.Model):
    class AchievementType(models.TextChoices):
        OLYMPIAD = 'olympiad', 'Олимпиада'
        CONTEST = 'contest', 'Конкурс'
        VOLUNTEER = 'volunteer', 'Волонтерство'
        SPORT = 'sport', 'Спортивное достижение'
        CREATIVE = 'creative', 'Творческое достижение'
        OTHER = 'other', 'Иное'

    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='achievements', verbose_name='Заявление')
    title = models.CharField('Название достижения', max_length=255)
    achievement_type = models.CharField('Тип достижения', max_length=20, choices=AchievementType.choices, default=AchievementType.OTHER)
    points = models.DecimalField('Баллы', max_digits=4, decimal_places=2, default=0)
    note = models.CharField('Примечание', max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-points', 'title']
        verbose_name = 'Достижение'
        verbose_name_plural = 'Достижения'

    def __str__(self):
        return f'{self.title} ({self.points})'
