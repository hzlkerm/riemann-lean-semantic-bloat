import bloat_analiz


def test_dosya_tara_counts_code_lines_and_patterns(tmp_path):
    source = tmp_path / "sample.lean"
    source.write_text(
        "-- anyGeometry in a comment\n"
        "def example := anyGeometry\n"
        "theorem sample : True := by\n"
        "  trivial\n",
        encoding="utf-8",
    )

    result = bloat_analiz.dosya_tara(str(source))

    assert result is not None
    assert result["dosya"] == 1
    assert result["any_geom"] == 1
    assert result["theorem_def"] == 1
    assert result["bos_dosya"] == 1


def test_geometry_candidate_flag(tmp_path):
    source = tmp_path / "geometry.lean"
    source.write_text("def shape := GeoP\n", encoding="utf-8")

    result = bloat_analiz.dosya_tara(str(source))

    assert result is not None
    assert result["geo_dosya"] == 1
    assert result["bos_dosya"] == 0


def test_missing_file_is_skipped(tmp_path):
    result = bloat_analiz.dosya_tara(str(tmp_path / "missing.lean"))
    assert result is None
