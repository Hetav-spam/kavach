from kavach.classify import by_rules
from kavach.crypto import KeyRing, decrypt_file, encrypt_file, generate_master_secret
from kavach.search import safe_snippet, to_fts_query


def test_wrap_roundtrip_and_binding():
    ring = KeyRing(generate_master_secret())
    dek, blob = encrypt_file(b"secret salary", "doc1")
    wk = ring.wrap(dek, "doc1")
    assert ring.unwrap(wk, "doc1") == dek
    assert decrypt_file(blob, dek, "doc1") == b"secret salary"
    try:
        ring.unwrap(wk, "doc2")
        raise AssertionError("wrapped key must be bound to its document id")
    except Exception as exc:
        assert "InvalidTag" in type(exc).__name__


def test_other_master_cannot_unwrap():
    a, b = KeyRing(generate_master_secret()), KeyRing(generate_master_secret())
    wk = a.wrap(b"k" * 32, "d")
    try:
        b.unwrap(wk, "d")
        raise AssertionError
    except Exception as exc:
        assert "InvalidTag" in type(exc).__name__


def test_fts_query_is_safe():
    assert to_fts_query('relocation bonus') == '"relocation" AND "bonus"*'
    assert to_fts_query('"relocation bonus"') == '"relocation bonus"'
    assert to_fts_query('a" OR 1=1 --') is not None
    assert to_fts_query('   ') is None


def test_snippet_escapes_html():
    assert safe_snippet("<script>\x02x\x03</script>") == "&lt;script&gt;<mark>x</mark>&lt;/script&gt;"


def test_rules_pick_best_and_tie_defers():
    types = {"Payslip": ["net pay", "payslip"], "Offer letter": ["offer letter"]}
    assert by_rules("Payslip ... Net pay: 100", "x.pdf", types).doc_type == "Payslip"
    assert by_rules("nothing here", "x.pdf", types) is None
    assert by_rules("payslip and offer letter", "x.pdf", types) is None
