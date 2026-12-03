from django.contrib import admin
from .models import Commitment, HeroContent, Program, Statistic


@admin.register(HeroContent)
class HeroContentAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'updated_at')
    list_filter = ('is_active',)


@admin.register(Statistic)
class StatisticAdmin(admin.ModelAdmin):
    list_display = ('value', 'label', 'order')


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'updated_at')


@admin.register(Commitment)
class CommitmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'order')
