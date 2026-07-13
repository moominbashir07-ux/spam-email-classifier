import pytest
from src.preprocessing.text_cleaner import TextCleaner
from src.preprocessing.tokenizer import Tokenizer
from src.preprocessing.normalizer import Normalizer
from src.preprocessing.exceptions import EmptyText, InvalidInputText
from src.preprocessing.pipeline import PreprocessingPipeline

def test_cleaner_urls_emails():
    text = "Visit http://example.com or email me@test.com"
    res = TextCleaner.remove_urls(text)
    res = TextCleaner.remove_emails(res)
    assert "example.com" not in res
    assert "me@test.com" not in res

def test_cleaner_emoji():
    text = "Hello world 😀"
    assert "😀" not in TextCleaner.remove_emoji(text)

def test_contractions():
    assert TextCleaner.expand_contractions("I'm happy") == "I am happy"

def test_normalizer():
    assert Normalizer.normalize_repeated_chars("loooove") == "loove"
    assert Normalizer.normalize_numbers("I have 100 dollars") == "I have <NUM> dollars"

def test_pipeline_empty():
    pipeline = PreprocessingPipeline("dummy_config.yaml")
    with pytest.raises(InvalidInputText):
        pipeline.process("")

def test_pipeline_all_punctuation():
    pipeline = PreprocessingPipeline("dummy_config.yaml")
    with pytest.raises(EmptyText):
        pipeline.process("!!! ???")

def test_pipeline_valid_text():
    pipeline = PreprocessingPipeline("dummy_config.yaml")
    result = pipeline.process("Hello!! I'm winning 100 dollars http://spam.com 😀")
    assert "<NUM>" in result
    assert "win" in result
    assert "spam.com" not in result
