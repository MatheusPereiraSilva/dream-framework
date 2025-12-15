from dream import Memory

def test_ingest_and_retrieve():
    mem = Memory()
    mem.ingest("User likes strategy games")

    results = mem.retrieve("strategy")

    assert len(results) == 1
    assert "strategy" in results[0]["content"].lower()