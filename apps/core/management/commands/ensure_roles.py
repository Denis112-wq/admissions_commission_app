from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Creates base user roles for the admission application.'

    def handle(self, *args, **options):
        groups = ['Администратор', 'Секретарь приемной комиссии']
        for name in groups:
            Group.objects.get_or_create(name=name)
        self.stdout.write(self.style.SUCCESS('Базовые роли созданы или уже существуют.'))
