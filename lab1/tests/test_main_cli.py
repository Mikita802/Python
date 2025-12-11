def test_cli_basic_flow(monkeypatch, capsys, tmp_path):
    # Подготовка
    csv_file = tmp_path / "test.csv"
    csv_file.write_text("id,name,grade1\n1,Алиса,85", encoding="utf-8")

    inputs = iter([
        "1", str(csv_file),   # загрузить
        "3",                  # показать всех
        "8", "1",             # топ-1
        "0"                   # выход
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    from lab.main import main
    try:
        main()
    except SystemExit:
        pass  # ожидаем выход через exit()

    captured = capsys.readouterr()
    assert "Алиса" in captured.out
    assert "Среднее:" in captured.out