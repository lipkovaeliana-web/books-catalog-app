from django.test import TestCase
from django.urls import reverse

from .models import Book, Genre, Tag
from .views import BookForm

class BookTestCase(TestCase):

    def setUp(self):
        self.genre = Genre.objects.create(name="Test žánr")
        self.tag1 = Tag.objects.create(name="Tag1")
        self.tag2 = Tag.objects.create(name="Tag2")

    def test_create_book(self):
        book = Book.objects.create(
            title="Test Kniha",
            author="Autor",
            genre=self.genre
        )
        book.tags.add(self.tag1, self.tag2)

        self.assertEqual(book.title, "Test Kniha")
        self.assertEqual(book.author, "Autor")
        self.assertEqual(book.genre, self.genre)
        self.assertIn(self.tag1, book.tags.all())
        self.assertIn(self.tag2, book.tags.all())

    def test_book_list_view(self):
        book = Book.objects.create(
            title="Test Kniha",
            author="Autor",
            genre=self.genre
        )

        url = reverse('book_list')
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertIn(bytes(book.title, "utf-8"), response.content)

    def test_valid_form(self):
        data = {
            "title": "Test Kniha",
            "author": "Autor",
            "genre": self.genre.id
        }
        form = BookForm(data=data)
        self.assertTrue(form.is_valid())

    def test_invalid_form(self):
        data = {
            "title": "",
            "author": "",
            "genre": self.genre.id
        }
        form = BookForm(data=data)
        self.assertFalse(form.is_valid())
