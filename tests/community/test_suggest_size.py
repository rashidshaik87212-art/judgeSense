from judgesense_community import __main__ as cli


def test_size_limit(monkeypatch, capsys):
    models = [{"model": "small", "size_gb": 3, "fits": "laptop"},
              {"model": "large", "size_gb": 3.5, "fits": "desktop"}]
    monkeypatch.setattr(cli.suggest, "suggest", lambda: models)

    assert cli.main(["suggest"]) == 0
    assert capsys.readouterr().out == "small  3 GB  laptop\nlarge  3.5 GB  desktop\n"

    assert cli.main(["suggest", "--max-gb", "3"]) == 0
    assert capsys.readouterr().out == "small  3 GB  laptop\n"

    assert cli.main(["suggest", "--max-gb", "2.5"]) == 0
    assert capsys.readouterr().out == "No suggestions of 2.5 GB or less.\n"


def test_size_limit_must_be_above_zero(monkeypatch, capsys):
    models = [{"model": "small", "size_gb": 3, "fits": "laptop"}]
    monkeypatch.setattr(cli.suggest, "suggest", lambda: models)

    for limit in ("0", "-1", "nan"):
        assert cli.main(["suggest", "--max-gb", limit]) == 2
        captured = capsys.readouterr()
        assert captured.out == ""
        assert captured.err == "ERROR: --max-gb needs a number above 0.\n"

    assert cli.main(["suggest", "--max-gb", "inf"]) == 0
    assert capsys.readouterr().out == "small  3 GB  laptop\n"
