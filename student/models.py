from django.db import models
from django.contrib.auth.models import User


class Institution(models.Model):

    name = models.CharField(
        max_length=200,
        unique=True
    )

    admin = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='institution'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name


class Student(models.Model):

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]

    # Hidden backend relationship.
    # User will NOT enter this in the student form.
    institution = models.ForeignKey(
        Institution,
        on_delete=models.CASCADE,
        related_name='students',
        null=True,
        blank=True
    )

    full_name = models.CharField(
        max_length=100
    )

    age = models.PositiveIntegerField()

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    course = models.CharField(
        max_length=100
    )

    email = models.EmailField(
    )

    phone = models.CharField(
        max_length=15
    )

    admission_date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='Active'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['institution', 'email'],
                name='unique_student_email_per_institution'
            )
        ]
    def __str__(self):
        return self.full_name