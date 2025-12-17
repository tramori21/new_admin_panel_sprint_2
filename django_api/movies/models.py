import uuid
from django.db import models


class TimeStampedMixin(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class FilmWorkType(models.TextChoices):
    MOVIE = 'movie', 'Movie'
    TV_SHOW = 'tv_show', 'TV Show'


class FilmWork(TimeStampedMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    creation_date = models.DateField(null=True, blank=True)
    rating = models.FloatField(null=True, blank=True)
    type = models.CharField(max_length=50, choices=FilmWorkType.choices)

    class Meta:
        db_table = 'content.film_work'


class Genre(TimeStampedMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    class Meta:
        db_table = 'content.genre'


class Person(TimeStampedMixin):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    full_name = models.CharField(max_length=255)

    class Meta:
        db_table = 'content.person'


class GenreFilmWork(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    film_work = models.ForeignKey(FilmWork, on_delete=models.CASCADE)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'content.genre_film_work'
        unique_together = ('film_work', 'genre')


class PersonFilmWork(models.Model):
    ACTOR = 'actor'
    WRITER = 'writer'
    DIRECTOR = 'director'

    ROLE_CHOICES = [
        (ACTOR, 'Actor'),
        (WRITER, 'Writer'),
        (DIRECTOR, 'Director'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    film_work = models.ForeignKey(FilmWork, on_delete=models.CASCADE)
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    role = models.CharField(max_length=50, choices=ROLE_CHOICES)
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'content.person_film_work'
        unique_together = ('film_work', 'person', 'role')
