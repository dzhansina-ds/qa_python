import pytest
from main import BooksCollector


class TestBooksCollector:

    @pytest.mark.parametrize('name', ['Ф','Лолиталолиталолиталолиталолиталолиталоли'])
    def test_add_new_book_add_books_with_min_and_max_valid_length(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name in collector.books_genre

    @pytest.mark.parametrize('name', ['','Лолиталолиталолиталолиталолиталолиталолит'])
    def test_add_new_book_dont_add_books_with_invalid_length(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert name not in collector.books_genre

    def test_add_new_book_add_one_book_without_genre (self):
        collector = BooksCollector()
        collector.add_new_book('Большие надежды')
        assert 'Большие надежды' in collector.books_genre
        assert collector.books_genre['Большие надежды'] == ''

    def test_set_book_genre_from_list_success(self):
        collector = BooksCollector()
        collector.add_new_book('Трое в лодке, не считая собаки')
        collector.set_book_genre('Трое в лодке, не считая собаки', 'Комедии')
        assert collector.books_genre['Трое в лодке, не считая собаки'] == 'Комедии'

    def test_set_book_genre_for_non_existent_book(self):
        collector = BooksCollector()
        collector.set_book_genre('Кладбище домашних животных','Ужасы')
        assert 'Кладбище домашних животных' not in collector.books_genre

    def test_get_book_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book('Гроздья гнева')
        collector.get_book_genre('Гроздья гнева')
        assert collector.get_book_genre('Гроздья гнева') == ''

    def test_get_books_with_specific_genre_success(self):
        collector = BooksCollector()
        collector.books_genre = {'Пикник у обочины':'Фантастика', 'Кладбище домашних животных':'Ужасы', 'Снеговик':'Детективы', 'Трое в лодке, не считая собаки':'Комедии'}
        collector.get_books_with_specific_genre('Детективы')
        assert 'Снеговик' in collector.get_books_with_specific_genre('Детективы')

    def test_get_books_with_specific_genre_no_book_found(self):
        collector = BooksCollector()
        collector.books_genre = {'Пикник у обочины':'Фантастика', 'Кладбище домашних животных':'Ужасы', 'Снеговик':'Детективы', 'Трое в лодке, не считая собаки':'Комедии'}
        collector.get_books_with_specific_genre('Мультфильмы')
        assert collector.get_books_with_specific_genre('Мультфильмы')==[]

    def test_get_books_genre_not_empty_dict(self):
        collector = BooksCollector()
        collector.books_genre = {'Пикник у обочины':'Фантастика'}
        assert collector.get_books_genre() == {'Пикник у обочины':'Фантастика'}

    def test_get_books_genre_empty_dict(self):
        collector = BooksCollector()
        assert collector.get_books_genre() == {}

    def test_get_books_for_children_empty_dict(self):
        collector = BooksCollector()
        assert collector.get_books_for_children() == []

    def test_get_books_for_children_returns_allowed(self):
        collector = BooksCollector()
        collector.books_genre = {
            'Приключения медвежонка Паддингтона': 'Мультфильмы',
            'Пикник у обочины':'Фантастика', 
            'Кладбище домашних животных':'Ужасы', 
            'Снеговик':'Детективы', 
            'Трое в лодке, не считая собаки':'Комедии'
            }
        assert 'Приключения медвежонка Паддингтона' in collector.get_books_for_children()
        assert len (collector.get_books_for_children()) == 3

    def test_add_book_in_favorites_add_one_book_from_dict(self):
        collector = BooksCollector()
        collector.books_genre = {'Пикник у обочины':'Фантастика', 'Кладбище домашних животных':'Ужасы', 'Снеговик':'Детективы', 'Трое в лодке, не считая собаки':'Комедии'}
        collector.add_book_in_favorites('Трое в лодке, не считая собаки')
        assert 'Трое в лодке, не считая собаки' in collector.favorites

    def test_add_book_in_favorites_add_book_not_from_dict(self):
        collector = BooksCollector()
        collector.books_genre = {'Пикник у обочины':'Фантастика', 'Кладбище домашних животных':'Ужасы', 'Снеговик':'Детективы', 'Трое в лодке, не считая собаки':'Комедии'}
        collector.add_book_in_favorites('Приключения медвежонка Паддингтона')
        assert 'Приключения медвежонка Паддингтона' not in collector.favorites

    def test_delete_book_from_favorites_delete_one_book(self):
        collector = BooksCollector()
        collector.books_genre = {'Приключения медвежонка Паддингтона': 'Мультфильмы','Пикник у обочины':'Фантастика', 'Трое в лодке, не считая собаки':'Комедии'}
        collector.add_book_in_favorites('Приключения медвежонка Паддингтона')
        collector.add_book_in_favorites('Трое в лодке, не считая собаки')
        collector.delete_book_from_favorites('Трое в лодке, не считая собаки')
        assert len(collector.favorites) == 1
        assert 'Трое в лодке, не считая собаки' not in collector.favorites

    def test_get_list_of_favorites_books_get_empty_list(self):
        collector = BooksCollector()
        assert collector.get_list_of_favorites_books() == []


