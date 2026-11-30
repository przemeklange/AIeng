from ai_lab import main


def test_main_prints_hello(capsys):
    main()
    assert "Hello" in capsys.readouterr().out
