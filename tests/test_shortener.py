from app.services.shortener import encode_id

def test_encode_id_deterministic():
    assert encode_id(12345) == encode_id(12345)

def test_encode_id_unique_for_different_ids():
    codes = {encode_id(i) for i in range(1, 1000)}
    assert len(codes) == 999

def test_encode_id_max_length():
    for i in range(1, 10000):
        assert len(encode_id(i)) <= 8
