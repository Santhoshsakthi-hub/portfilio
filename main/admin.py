from django.contrib import admin
from .models import Skill, Project, Experience, ContactMessage, SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'location', 'is_available']


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'icon']
    list_editable = ['proficiency', 'category']
    list_filter = ['category']
    search_fields = ['name']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'is_featured']
    list_editable = ['is_featured', 'category']
    list_filter = ['category', 'is_featured']
    search_fields = ['title']


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['title', 'organization', 'exp_type', 'duration']
    list_editable = ['exp_type']
    list_filter = ['exp_type']
    search_fields = ['title', 'organization']


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'is_read']
    list_editable = ['is_read']
    list_filter = ['is_read']
    search_fields = ['name', 'email']
    readonly_fields = ['name', 'email', 'subject', 'message']