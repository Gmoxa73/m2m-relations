from django.contrib import admin
from django.forms import BaseInlineFormSet
from django.core.exceptions import ValidationError

from .models import Article, Tag, Scope

class ScopeInlineFormSet(BaseInlineFormSet):
    def clean(self):
        super().clean()
        # Подсчитать количество is_main среди форм, не помеченных удалёнными
        main_count = 0
        for form in self.forms:
            if form.cleaned_data.get('DELETE', False):
                continue
            if form.cleaned_data.get('is_main', False):
                main_count += 1
        if main_count != 1:
            raise ValidationError('У статьи должен быть ровно один основной раздел (is_main).')

class ScopeInline(admin.TabularInline):
    model = Scope
    formset = ScopeInlineFormSet
    extra = 1

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [ScopeInline]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name',)
