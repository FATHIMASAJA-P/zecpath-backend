from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import User, Role
from core.models import Candidate, Employer


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.role == Role.CANDIDATE:
            Candidate.objects.create(
                user=instance,
                full_name=instance.email.split('@')[0]
            )
        elif instance.role == Role.EMPLOYER:
            Employer.objects.create(
                user=instance,
                company_name="My Company"
            )