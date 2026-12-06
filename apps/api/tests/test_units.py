from vaqard.classify import by_rules
from vaqard.crypto import KeyRing, decrypt_file, encrypt_file, generate_master_secret
from vaqard.search import safe_snippet, to_fts_query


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


def test_provider_switch(monkeypatch):
    from vaqard import classify as c

    calls = []
    monkeypatch.setattr(c, "by_gemini", lambda *a: calls.append("gemini") or c.Classification("Payslip", "gemini", 0.9))
    monkeypatch.setattr(c, "by_ollama", lambda *a: calls.append("ollama") or None)
    types = {"Payslip": ["payslip"], "Other": []}
    monkeypatch.setenv("VAQARD_AI_PROVIDER", "gemini")
    assert c.classify("no keywords", "x.pdf", types, "", "", 1).source == "gemini"
    monkeypatch.setenv("VAQARD_AI_PROVIDER", "ollama")
    assert c.classify("no keywords", "x.pdf", types, "", "", 1).source == "fallback"
    monkeypatch.setenv("VAQARD_AI_PROVIDER", "none")
    assert c.classify("no keywords", "x.pdf", types, "", "", 1).source == "fallback"
    assert c.classify("payslip", "x.pdf", types, "", "", 1).source == "rules"
    assert calls == ["gemini", "ollama"]


def test_mask_ids():
    from vaqard.masking import mask_ids

    text, n = mask_ids("Aadhaar 2345-6789-0124 / 234567890124, acct 000123456789, bad 2345 6789 0125, PAN ABCPM1234Z")
    assert "XXXX XXXX 0124" in text and "000123456789" in text and "2345 6789 0125" in text
    assert "XXXXXX234Z" in text and n == {"aadhaar": 2, "pan": 1}
