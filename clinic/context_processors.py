from clinic.models import DisplayGroup


def navigation(request):
    return {'display_groups': DisplayGroup.objects.prefetch_related('categories').all()}
