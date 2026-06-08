import pytest


from memes import MemeCollection


@pytest.fixture
def empty_collection():
    return MemeCollection()


@pytest.fixture
def collection_with_memes():
    collection = MemeCollection()
    collection.add_meme("А я когда полечу в Египет", "видео", "170")
    collection.add_meme("Ничёсе", "ситуация", "73")
    collection.add_meme("Вам чай с сахаром или с моими слезами", "игра", "300")
    collection.add_meme("Я даже не буду ничего. У меня 32 кабинет", "видео", "80")
    return collection


@pytest.fixture
def collection_with_memes_cleanup(collection_with_memes):
    yield collection_with_memes
    collection_with_memes.memes.clear()
