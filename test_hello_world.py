from hello_world import main


def test_hello_world_output(capsys):
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello World\n"
