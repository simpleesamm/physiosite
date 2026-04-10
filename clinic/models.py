from django.db import models
from django.utils.text import slugify


class DisplayGroup(models.Model):
    """Top-level grouping shown on the home page (e.g. Musculoskeletal & Sports)."""

    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, blank=True)
    icon = models.CharField(max_length=10, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class ServiceCategory(models.Model):
    """A clinical service category (e.g. Orthopedic Injuries)."""

    display_group = models.ForeignKey(
        DisplayGroup, on_delete=models.CASCADE, related_name='categories'
    )
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField(blank=True)
    image_url = models.URLField(max_length=500, blank=True, help_text='Card background image URL.')
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Service Category'
        verbose_name_plural = 'Service Categories'

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Condition(models.Model):
    """A specific condition under a service category (e.g. ACL Injury)."""

    service_category = models.ForeignKey(
        ServiceCategory, on_delete=models.CASCADE, related_name='conditions'
    )
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    summary = models.TextField(blank=True)
    description = models.TextField(blank=True)
    search_keywords = models.TextField(
        blank=True,
        help_text='Comma-separated keywords that surface this condition in search.',
    )
    image_url = models.URLField(max_length=500, blank=True, help_text='Hero/card image URL.')

    class Meta:
        ordering = ['name']

    def __str__(self) -> str:
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Physio(models.Model):
    """A physiotherapist who treats one or more conditions."""

    conditions = models.ManyToManyField(Condition, related_name='physios', blank=True)
    name = models.CharField(max_length=150)
    title = models.CharField(max_length=150, blank=True)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='physios/', blank=True, null=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Physios'

    def __str__(self) -> str:
        return self.name

    @property
    def initials(self) -> str:
        parts = self.name.replace('Dr.', '').replace('Prof.', '').strip().split()
        return ''.join(p[0].upper() for p in parts[:2] if p)


class ConditionMedia(models.Model):
    """A YouTube video or image associated with a condition."""

    YOUTUBE = 'youtube'
    IMAGE = 'image'
    MEDIA_TYPE_CHOICES = [(YOUTUBE, 'YouTube Video'), (IMAGE, 'Image')]

    condition = models.ForeignKey(Condition, on_delete=models.CASCADE, related_name='media')
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPE_CHOICES)
    youtube_id = models.CharField(
        max_length=30,
        blank=True,
        help_text='YouTube video ID only (e.g. dQw4w9WgXcQ), not the full URL.',
    )
    image = models.ImageField(upload_to='conditions/', blank=True, null=True)
    image_url = models.URLField(
        max_length=500,
        blank=True,
        help_text='External image URL (used when no uploaded image is provided).',
    )
    caption = models.CharField(max_length=255, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = 'Condition Media'
        verbose_name_plural = 'Condition Media'

    def __str__(self) -> str:
        return f'{self.condition.name} — {self.get_media_type_display()} #{self.pk}'

    @property
    def embed_url(self) -> str | None:
        if self.media_type == self.YOUTUBE and self.youtube_id:
            return f'https://www.youtube.com/embed/{self.youtube_id}'
        return None

    @property
    def src(self) -> str:
        """Safe image URL — prefers uploaded file, falls back to external URL."""
        if self.media_type == self.IMAGE:
            if self.image and self.image.name:
                return self.image.url
            return self.image_url
        return ''