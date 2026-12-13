from django.contrib import admin

from flights.models import Vuelo

# Register your models here.
@admin.register(Vuelo)
class VueloAdmin(admin.ModelAdmin):
    list_display = ('id', 'origin_country', 'call_sign', 'last_seen', 'longitude', 'latitude')
    search_fields = ('id', 'origin_country', 'call_sign')
    list_filter = ('origin_country', 'last_seen', )
    date_hierarchy = 'last_seen'