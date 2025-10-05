from typing import Any
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.utils import timezone
#managers

class Filter_Based_On_is_deleted(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)


class Filter_deleted(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=True)

class Filter_Non_Deleted_User(BaseUserManager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=False)

class Filter_Deleted_User(BaseUserManager):
    def get_queryset(self):
        return super().get_queryset().filter(is_deleted=True)

# Create your models here.

class User(AbstractUser):
    name = models.CharField(max_length=400, blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    username = models.CharField(max_length=25, blank=True, null=True, unique=True)
    is_deleted = models.BooleanField(default=False)
    objects = Filter_Non_Deleted_User()

    all_objects = BaseUserManager()
    deleted_objects = Filter_Deleted_User()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]:
        self.is_deleted = True
        self.save()

    def __str__(self):
        return self.name

class Staff(models.Model):
    name = models.CharField(max_length=400, blank=True, null=True)
    contact = models.CharField(max_length=400, blank=True, null=True)
    staff_type = models.CharField(max_length=400, choices=(('Driver', 'Driver'), ('Helper', 'Helper')), null=True, blank=True)
    address = models.CharField(max_length=400, null=True, blank=True)
    is_deleted = models.BooleanField(default=False)
    objects = Filter_Based_On_is_deleted()

    deleted_objects = Filter_deleted()
    all_objects = models.Manager()

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]:
        self.is_deleted = True
        self.save()

    def __str__(self):
        return str(self.name)

class Bus(models.Model):
    bus_no = models.IntegerField(null=True, blank=True)
    vehicle_no = models.CharField(max_length=400, null=True, blank=True)
    driver = models.ForeignKey(Staff, on_delete=models.CASCADE, null=True, blank=True, related_name='driver')
    helper = models.ForeignKey(Staff, on_delete=models.CASCADE, null=True, blank=True, related_name='helper')
    seat_capacity = models.IntegerField(null=True, blank=True)
    permit = models.DateField(null=True, blank=True)
    fitness = models.DateField(null=True, blank=True)
    insurance = models.DateField(null=True, blank=True)
    road_tax = models.DateField(null=True, blank=True)
    pollution = models.DateField(null=True, blank=True)
    service_due = models.IntegerField(null=True, blank=True)
    is_deleted = models.BooleanField(default=False)
    objects = Filter_Based_On_is_deleted()

    deleted_objects = Filter_deleted()
    all_objects = models.Manager()

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]:
        self.is_deleted = True
        self.save()

    def __str__(self):
        return str(self.bus_no)

    class Meta:
        ordering = ["bus_no"]


class BusFuel(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, null=True, blank=True)
    quantity = models.IntegerField(null=True, blank=True)
    distance = models.IntegerField(null=True, blank=True)
    date = models.DateField(null=True, blank=True)
    rate = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_deleted = models.BooleanField(default=False)
    objects = Filter_Based_On_is_deleted()

    deleted_objects = Filter_deleted()
    all_objects = models.Manager()

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]:
        self.is_deleted = True
        self.save()


class BusLog(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, null=True, blank=True)
    entry = models.DateTimeField(null=True, blank=True)
    exit = models.DateTimeField(null=True, blank=True)
    is_deleted = models.BooleanField(default=False)
    objects = Filter_Based_On_is_deleted()

    deleted_objects = Filter_deleted()
    all_objects = models.Manager()

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]:
        self.is_deleted = True
        self.save()


class Route(models.Model):
    route = models.CharField(max_length=255, null=True, blank=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='child')
    is_deleted = models.BooleanField(default=False)
    objects = Filter_Based_On_is_deleted()

    deleted_objects = Filter_deleted()
    all_objects = models.Manager()

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]:
        self.is_deleted = True
        self.save()
    def __str__(self):
        return str(self.route)


class BusRoute(models.Model):
    bus = models.OneToOneField(Bus, on_delete=models.CASCADE, null=True, blank=True, related_name="route")
    route = models.ForeignKey(Route, on_delete=models.CASCADE, null=True, blank=True, related_name="bus")
    is_deleted = models.BooleanField(default=False)
    objects = Filter_Based_On_is_deleted()

    deleted_objects = Filter_deleted()
    all_objects = models.Manager()

    def delete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]:
        self.is_deleted = True
        self.save()

class Logs(models.Model):
    timestamp = models.DateTimeField(default=timezone.now)
    action = models.CharField(max_length=10)
    table = models.CharField(max_length=20)
    data = models.JSONField()

    def __str__(self):
        return f"{self.timestamp} - {self.action} - {self.table}"


class BusSubRoute(models.Model):
    bus = models.ForeignKey(Bus, on_delete=models.CASCADE, null=True, blank=True, related_name="subroute")
    route = models.ForeignKey(Route, on_delete=models.CASCADE, null=True, blank=True)
    order = models.PositiveIntegerField(null=True, blank=True)

class Setting(models.Model):
    key = models.CharField(max_length=100)
    value = models.CharField(max_length=100)

    def __str__(self):
        return str(self.key)
