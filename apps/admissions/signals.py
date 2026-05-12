from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from .models import Achievement


@receiver(post_save, sender=Achievement)
def update_application_score_after_achievement_save(sender, instance, **kwargs):
    instance.application.refresh_total_score(save=True)


@receiver(post_delete, sender=Achievement)
def update_application_score_after_achievement_delete(sender, instance, **kwargs):
    instance.application.refresh_total_score(save=True)
