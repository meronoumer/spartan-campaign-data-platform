import pandas as pd

from src.transformations.clean_target_3_dossier import clean_money, clean_text


def test_clean_money_removes_commas():
    assert clean_money("2,482.43") == "2482.43"


def test_clean_text_strips_whitespace():
    assert clean_text(" No") == "No"


def test_filer_id_preserves_leading_zeros():
    df = pd.DataFrame({"filer_id": ["00090319"]})

    df["filer_id"] = df["filer_id"].map(clean_text)

    assert df.loc[0, "filer_id"] == "00090319"
    assert isinstance(df.loc[0, "filer_id"], str)


def test_bar_number_remains_text():
    df = pd.DataFrame({"bar_number": ["24067148"]})

    df["bar_number"] = df["bar_number"].map(clean_text)

    assert df.loc[0, "bar_number"] == "24067148"
    assert isinstance(df.loc[0, "bar_number"], str)