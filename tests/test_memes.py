import pytest


# 2. Проверка базовых сценариев работы коллекции.
def test_feed_starts_empty(empty_collection):
    assert empty_collection.memes == []


def test_seeded_feed_has_items(collection_with_memes):
    assert len(collection_with_memes.memes) > 0


def test_add_entry_success(empty_collection):
    amount_before = len(empty_collection.memes)

    operation_status = empty_collection.add_meme("новый мем", "коты", 15)

    assert operation_status == "Success"
    assert len(empty_collection.memes) == amount_before + 1
    assert empty_collection.memes[-1] == {
        "title": "новый мем",
        "category": "коты",
        "likes": 15,
    }


# 3. Проверка поиска по категории.
def test_find_existing_category(collection_with_memes):
    found_items = collection_with_memes.get_by_category("ситуация")

    assert found_items == [{"title": "Ничёсе", "category": "ситуация", "likes": "73"}]


def test_find_missing_category(collection_with_memes):
    found_items = collection_with_memes.get_by_category("политика")

    assert found_items == []


# 4. Проверка определения самого популярного мема.
def test_popular_from_empty_returns_none(empty_collection):
    assert empty_collection.get_most_popular() is None


def test_popular_returns_max_likes(collection_with_memes):
    leader = collection_with_memes.get_most_popular()

    assert leader == {
        "title": "Вам чай с сахаром или с моими слезами",
        "category": "игра",
        "likes": "300",
    }


def test_popular_with_equal_likes_returns_any_top(empty_collection):
    empty_collection.add_meme("мем 1", "коты", "100")
    empty_collection.add_meme("мем 2", "видео", "100")
    empty_collection.add_meme("мем 3", "игра", "20")

    leader = empty_collection.get_most_popular()

    assert leader in [
        {"title": "мем 1", "category": "коты", "likes": "100"},
        {"title": "мем 2", "category": "видео", "likes": "100"},
    ]


# 5. Проверка очистки коллекции.
def test_clear_empties_feed(collection_with_memes_cleanup):
    collection_with_memes_cleanup.clear()

    assert collection_with_memes_cleanup.memes == []


# 6. Проверка валидации входных данных с параметризацией.
@pytest.mark.parametrize(
    "raw_title, raw_category, raw_likes",
    [
        (123, "категория", 10),
        ("тестовый мем", 123, 10),
        ("тестовый мем", "категория", "много"),
        ("", "категория", 10),
        ("тестовый мем", "", 10),
        ("тестовый мем", "категория", -1),
    ],
)
def test_add_rejects_invalid_payload(empty_collection, raw_title, raw_category, raw_likes):
    amount_before = len(empty_collection.memes)

    operation_status = empty_collection.add_meme(raw_title, raw_category, raw_likes)

    assert operation_status != "Success"
    assert len(empty_collection.memes) == amount_before


@pytest.mark.parametrize(
    "good_title, good_category, good_likes",
    [
        ("тестовый мем", "категория", 0),
        ("другой мем", "другая категория", 100),
    ],
)
def test_add_accepts_valid_payload(empty_collection, good_title, good_category, good_likes):
    operation_status = empty_collection.add_meme(good_title, good_category, good_likes)

    assert operation_status == "Success"
    assert empty_collection.memes[-1] == {
        "title": good_title,
        "category": good_category,
        "likes": good_likes,
    }
