from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from clinic.models import Condition, DisplayGroup, ServiceCategory


def home(request):
    display_groups = DisplayGroup.objects.prefetch_related('categories').all()
    return render(request, 'clinic/home.html', {'display_groups': display_groups})


def autocomplete(request):
    q = request.GET.get('q', '').strip()
    if len(q) < 2:
        return JsonResponse([], safe=False)

    conditions = (
        Condition.objects.filter(
            Q(name__icontains=q) | Q(search_keywords__icontains=q)
        )
        .select_related('service_category', 'service_category__display_group')
        .order_by('name')[:10]
    )

    data = [
        {
            'name': c.name,
            'category': c.service_category.name,
            'url': reverse('condition_detail', args=[c.slug]),
        }
        for c in conditions
    ]
    return JsonResponse(data, safe=False)


def service_group(request, group_slug):
    group = get_object_or_404(DisplayGroup, slug=group_slug)
    categories = group.categories.prefetch_related('conditions').all()
    return render(
        request,
        'clinic/service_group.html',
        {'group': group, 'categories': categories},
    )


def service_category(request, category_slug):
    category = get_object_or_404(ServiceCategory, slug=category_slug)
    conditions = category.conditions.all()
    return render(
        request,
        'clinic/service_category.html',
        {'category': category, 'conditions': conditions},
    )


def condition_detail(request, condition_slug):
    condition = get_object_or_404(
        Condition.objects.select_related(
            'service_category', 'service_category__display_group'
        ).prefetch_related('physios', 'media'),
        slug=condition_slug,
    )
    physios = condition.physios.all()
    videos = [m for m in condition.media.all() if m.media_type == 'youtube']
    images = [m for m in condition.media.all() if m.media_type == 'image']
    return render(
        request,
        'clinic/condition_detail.html',
        {
            'condition': condition,
            'physios': physios,
            'videos': videos,
            'images': images,
        },
    )
