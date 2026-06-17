import pytest


# 2. Проверка базовых сценариев работы коллекции.
def test_new_collection_is_empty(empty_collection):
    assert empty_collection.memes == []


def test_collection_with_memes_not_empty(filled_collection):
    assert len(filled_collection.memes) > 0


def test_add_meme_returns_success(empty_collection):
    count_before = len(empty_collection.memes)

    result = empty_collection.add_meme("новый мем", "коты", 15)

    assert result == "Success"
    assert len(empty_collection.memes) == count_before + 1
    assert empty_collection.memes[-1] == {
        "title": "новый мем",
        "category": "коты",
        "likes": 15,
    }


# 3. Проверка поиска по категории.
def test_get_by_category_returns_memes(filled_collection):
    result = filled_collection.get_by_category("ситуация")

    assert result == [{"title": "Ничёсе", "category": "ситуация", "likes": "73"}]


def test_get_by_category_not_found(filled_collection):
    result = filled_collection.get_by_category("политика")

    assert result == []


# 4. Проверка определения самого популярного мема.
def test_most_popular_empty_collection(empty_collection):
    assert empty_collection.get_most_popular() is None


def test_most_popular_returns_max_likes(filled_collection):
    result = filled_collection.get_most_popular()

    assert result == {
        "title": "Вам чай с сахаром или с моими слезами",
        "category": "игра",
        "likes": "300",
    }


def test_most_popular_equal_likes(empty_collection):
    empty_collection.add_meme("мем 1", "коты", "100")
    empty_collection.add_meme("мем 2", "видео", "100")
    empty_collection.add_meme("мем 3", "игра", "20")

    result = empty_collection.get_most_popular()

    assert result in [
        {"title": "мем 1", "category": "коты", "likes": "100"},
        {"title": "мем 2", "category": "видео", "likes": "100"},
    ]


# 5. Проверка очистки коллекции.
def test_clear_collection(filled_collection_cleanup):
    filled_collection_cleanup.clear()

    assert filled_collection_cleanup.memes == []


# 6. Проверка валидации входных данных с параметризацией.
@pytest.mark.parametrize(
    "title, category, likes",
    [
        (123, "категория", 10),
        ("тестовый мем", 123, 10),
        ("тестовый мем", "категория", "много"),
        ("", "категория", 10),
        ("тестовый мем", "", 10),
        ("тестовый мем", "категория", -1),
    ],
)
def test_add_meme_invalid_data(empty_collection, title, category, likes):
    count_before = len(empty_collection.memes)

    result = empty_collection.add_meme(title, category, likes)

    assert result != "Success"
    assert len(empty_collection.memes) == count_before


@pytest.mark.parametrize(
    "title, category, likes",
    [
        ("тестовый мем", "категория", 0),
        ("другой мем", "другая категория", 100),
    ],
)
def test_add_meme_valid_data(empty_collection, title, category, likes):
    result = empty_collection.add_meme(title, category, likes)

    assert result == "Success"
    assert empty_collection.memes[-1] == {
        "title": title,
        "category": category,
        "likes": likes,
    }
