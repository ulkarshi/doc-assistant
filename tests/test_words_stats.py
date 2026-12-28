from word_stats import average_words
import pytest

def test_average_words_empty_list():
    assert average_words([]) == 0



def test_average_words_multiple_texts():
    assert average_words(["hello world", "foo bar baz", "lorem"]) == 2
