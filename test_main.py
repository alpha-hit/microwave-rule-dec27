import os
import tempfile

import main


def test_line_within_limit():
    assert len(main.LINE) == 122
    assert len(main.LINE) <= 140


def test_single_line():
    assert "\n" not in main.LINE
    assert main.LINE.strip() == main.LINE


def test_polite_rule():
    low = main.LINE.lower()
    assert low.startswith("with deepest respect:")
    assert "salmon" in low
    assert "evacuation warning" in low
    assert low.endswith("use a lid.")


def test_write_entry():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
        try:
            path = main.write_entry(main.LINE)
            assert path == os.path.join(tmp, "entry.txt")
            with open(path, encoding="utf-8") as fh:
                assert fh.read() == main.LINE + "\n"
        finally:
            del os.environ["MAKEFUN_OUTPUT_DIR"]


if __name__ == "__main__":
    test_line_within_limit()
    test_single_line()
    test_polite_rule()
    test_write_entry()
    print("all tests passed")
