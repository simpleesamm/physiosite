from django.contrib import admin

from clinic.models import Condition, ConditionMedia, DisplayGroup, Physio, ServiceCategory


class ServiceCategoryInline(admin.TabularInline):
    model = ServiceCategory
    extra = 0
    fields = ('name', 'slug', 'order')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(DisplayGroup)
class DisplayGroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon', 'order')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ServiceCategoryInline]


class ConditionInline(admin.TabularInline):
    model = Condition
    extra = 0
    fields = ('name', 'slug', 'summary')
    prepopulated_fields = {'slug': ('name',)}
    show_change_link = True


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_group', 'order')
    list_filter = ('display_group',)
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ConditionInline]


class ConditionMediaInline(admin.TabularInline):
    model = ConditionMedia
    extra = 1
    fields = ('media_type', 'youtube_id', 'image', 'image_url', 'caption', 'order')


@admin.register(Condition)
class ConditionAdmin(admin.ModelAdmin):
    list_display = ('name', 'service_category', 'physio_count')
    list_filter = ('service_category__display_group', 'service_category')
    search_fields = ('name', 'search_keywords')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ConditionMediaInline]

    def physio_count(self, obj):
        return obj.physios.count()

    physio_count.short_description = 'Physios'


@admin.register(Physio)
class PhysioAdmin(admin.ModelAdmin):
    list_display = ('name', 'title', 'order')
    search_fields = ('name', 'title')
    filter_horizontal = ('conditions',)


@admin.register(ConditionMedia)
class ConditionMediaAdmin(admin.ModelAdmin):
    list_display = ('condition', 'media_type', 'caption', 'order')
    list_filter = ('media_type',)
