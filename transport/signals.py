from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.utils import timezone
from .models import Logs
import json

def get_serializable_data(instance):
    """
    Extract fields from the model instance that are serializable.
    """
    data = {}
    for field in instance._meta.fields:
        field_value = getattr(instance, field.name)
        try:
            # Try serializing the field value to JSON
            json.dumps(field_value)
            data[field.name] = field_value
        except (TypeError, ValueError):
            # If it's not serializable, skip it
            data[field.name] = str(field_value)
    return data

# Log save (insert and update)
@receiver(post_save)
def log_save(sender, instance, created, **kwargs):
    if sender == Logs:
        return  # Avoid logging log model actions to prevent recursion

    action = 'Insert' if created else 'Update'
    serializable_data = get_serializable_data(instance)

    Logs.objects.create(
        timestamp=timezone.now(),
        action=action,
        table=sender.__name__,
        data=serializable_data
    )

# Log delete
@receiver(post_delete)
def log_delete(sender, instance, **kwargs):
    if sender == Logs:
        return  # Avoid logging log model actions to prevent recursion

    serializable_data = get_serializable_data(instance)

    Logs.objects.create(
        timestamp=timezone.now(),
        action='Delete',
        table=sender.__name__,
        data=serializable_data
    )
