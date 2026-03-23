from django.db import models


class Genre(models.Model):
    name = models.CharField(max_length=80)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Žánr"
        verbose_name_plural = "Žánry"


class Tag(models.Model):
    name = models.CharField(max_length=30, verbose_name="Tag")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Tagy"


class Book(models.Model):
    title = models.CharField(max_length=200, verbose_name="Název knihy")
    author = models.CharField(max_length=180, verbose_name="Autor")
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, verbose_name="Žánr")
    tags = models.ManyToManyField("Tag", blank=True)

    def __str__(self):
        return f"{self.title} | {self.author}"

    class Meta:
        verbose_name = "Kniha"
        verbose_name_plural = "Knihy"