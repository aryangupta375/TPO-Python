from django.db import models


class GymMember(models.Model):
    DURATION_CHOICES = [
        ('Monthly', 'Monthly'),
        ('Quarterly', 'Quarterly'),
        ('Yearly', 'Yearly'),
    ]
    TYPE_CHOICES = [
        ('Without Personal Trainer', 'Without Personal Trainer'),
        ('With Personal Trainer', 'With Personal Trainer'),
        ('With Guardian', 'With Guardian'),
    ]

    # Member ID is created automatically by Django (field name: id)
    member_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    membership_duration = models.CharField(max_length=20, choices=DURATION_CHOICES)
    membership_type = models.CharField(max_length=30, choices=TYPE_CHOICES)

    def __str__(self):
        return self.member_name