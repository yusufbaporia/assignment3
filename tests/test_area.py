import pytest  
from src.area import calculate_area_square  
  
def test_calculate_area_square_negative():  
    with pytest.raises(TypeError):  
        calculate_area_square(-2)  
  
def test_calculate_area_square_string():  
    with pytest.raises(TypeError):  
        calculate_area_square("2")  
  
def test_calculate_area_square_list():  
    with pytest.raises(TypeError):  
        calculate_area_square([2])
# ---------- helper used by the three Student-ID tests ----------
def _assert_area_for_k(k: int):
    import math, pytest
    from src.area import calculate_area_square
    if int(math.isqrt(k)) ** 2 == k:
        side = int(math.isqrt(k))
        assert calculate_area_square(side) == k
    else:
        side = round(math.sqrt(k), 2)
        assert calculate_area_square(side) == pytest.approx(k, rel=1e-2, abs=1e-2)

# ---------- Student-ID tests ----------
def test_area_student_id_yusuf():
    _assert_area_for_k(90)

def test_area_student_id_brittney():
    _assert_area_for_k(68)

def test_area_student_id_pavan():
    _assert_area_for_k(53)
