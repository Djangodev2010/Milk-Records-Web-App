from django.contrib import admin
from .models import Month, MilkRecord, Year

# Register your models here.

class MonthAdmin(admin.ModelAdmin):
    """ ModelAdmin for Month Model """

    list_display = ('name', 'year', 'default_rate')
    search_fields = ('name', 'year')
    list_editable = ('default_rate',)

class MilkAdmin(admin.ModelAdmin):
    """ ModelAdmin for MilkRecord Model """

    list_display = ('month', 'quantity', 'rate')
    search_fields = ('month.year',)
    list_editable = ('rate', 'quantity')

# Registering all the models to the admin site
admin.site.register(Month, MonthAdmin)
admin.site.register(MilkRecord, MilkAdmin)
admin.site.register(Year)

