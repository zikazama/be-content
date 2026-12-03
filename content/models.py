from django.db import models


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class HeroContent(TimeStampedModel):
    kicker = models.CharField(max_length=120)
    title = models.CharField(max_length=180)
    subtitle = models.TextField()
    primary_cta_label = models.CharField(max_length=80)
    primary_cta_url = models.CharField(max_length=180, default='#program')
    secondary_cta_label = models.CharField(max_length=80)
    secondary_cta_url = models.CharField(max_length=180, default='#agenda')
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-is_active', '-updated_at']

    def __str__(self):
        return self.title


class Statistic(TimeStampedModel):
    value = models.CharField(max_length=40)
    label = models.CharField(max_length=120)
    description = models.CharField(max_length=180, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f'{self.value} {self.label}'


class Program(TimeStampedModel):
    title = models.CharField(max_length=120)
    summary = models.TextField()
    icon = models.CharField(max_length=20, default='◆')
    accent = models.CharField(max_length=24, default='#d97706')
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title


class Commitment(TimeStampedModel):
    title = models.CharField(max_length=120)
    summary = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return self.title
