from django.db import models
from django.utils.text import slugify

class Phone(models.Model):
    id = models.AutoField(primary_key=True)  # Основной ключ
    name = models.CharField(max_length=255, verbose_name="Название")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image = models.URLField(verbose_name="Ссылка на изображение")
    release_date = models.DateField(verbose_name="Дата выхода")
    lte_exists = models.BooleanField(verbose_name="Поддержка LTE")
    slug = models.SlugField(unique=True, verbose_name="Slug")  # Уникальный slug, генерируется из name

    def save(self, *args, **kwargs):
        # Автоматическая генерация slug из name при сохранении
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
