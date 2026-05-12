from django.db import models


class Faculty(models.Model):
    name = models.CharField('Название подразделения', max_length=200)
    code = models.CharField('Код подразделения', max_length=20, unique=True)
    description = models.TextField('Описание', blank=True)
    is_active = models.BooleanField('Активно', default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Подразделение'
        verbose_name_plural = 'Подразделения'

    def __str__(self):
        return f'{self.code} - {self.name}'


class Specialty(models.Model):
    class StudyForm(models.TextChoices):
        FULL_TIME = 'full_time', 'Очная'
        PART_TIME = 'part_time', 'Заочная'
        EVENING = 'evening', 'Очно-заочная'

    faculty = models.ForeignKey(Faculty, on_delete=models.PROTECT, related_name='specialties', verbose_name='Подразделение')
    code = models.CharField('Код специальности', max_length=20, unique=True)
    name = models.CharField('Название специальности', max_length=255)
    qualification = models.CharField('Квалификация', max_length=255, blank=True)
    study_form = models.CharField('Форма обучения', max_length=20, choices=StudyForm.choices, default=StudyForm.FULL_TIME)
    duration_years = models.DecimalField('Срок обучения, лет', max_digits=4, decimal_places=1, default=3.9)
    seats_budget = models.PositiveIntegerField('Бюджетные места', default=0)
    seats_paid = models.PositiveIntegerField('Платные места', default=0)
    is_active = models.BooleanField('Активна', default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['code', 'name']
        verbose_name = 'Специальность'
        verbose_name_plural = 'Специальности'

    def __str__(self):
        return f'{self.code} {self.name}'
