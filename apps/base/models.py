from django.db import models

# Create your models here.
class Info(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    logo = models.CharField(max_length=255, verbose_name="Логотип")
    icon = models.CharField(max_length=255, verbose_name="Иконка")
    email = models.CharField(max_length=255, verbose_name="Адресс email")
    phone = models.CharField(max_length=255, verbose_name="Номер телефона")
    locate = models.CharField(max_length=255, verbose_name="Адресс (Локация)")
    
    class Meta:
        verbose_name = "Базовая информация"
        verbose_name_plural = "Базовая информация"