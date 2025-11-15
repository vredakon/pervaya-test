from django.contrib import admin
from .models import *


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'parent_id']
    search_fields = ['name']
    list_per_page = 20
    list_filter = ['parent_id']


@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    
    list_display = [
        'status', 
        'operation_type', 
        'category',
        'subcategory', 
        'amount',
        'comment',
        'record_date', 
    ]
    
    list_filter = ['status', 'operation_type', 'category', 'subcategory', 'record_date']
    search_fields = ['comment', 'category__name']
    date_hierarchy = 'record_date'
    list_editable = ['amount']
    list_per_page = 50

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        form.base_fields['comment'].required = False

        return form


    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        
        if db_field.name == "subcategory":
            category_id = request.GET.get('category')
            
            if category_id:
                kwargs["queryset"] = Category.objects.filter(parent_id=category_id)
            else:
                kwargs["queryset"] = Category.objects.filter(parent__isnull=False)

        if db_field.name == 'category':
                kwargs["queryset"] = Category.objects.filter(parent__isnull=True)

        
        return super().formfield_for_foreignkey(db_field, request, **kwargs)