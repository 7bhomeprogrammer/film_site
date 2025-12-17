from django.db import models

class Movie(models.Model):
    title = models.CharField("Название", max_length=200)
    year = models.PositiveIntegerField("Год")
    poster = models.ImageField("Постер", upload_to='posters/')  # загружаем изображение
    description = models.TextField("Описание", blank=True)

    def __str__(self):
        return f"{self.title} ({self.year})"

    
    class Meta:
        verbose_name = "Фильм"
        verbose_name_plural = "Фильмы"









