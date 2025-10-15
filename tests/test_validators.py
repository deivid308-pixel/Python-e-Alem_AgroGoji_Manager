
import src.validators as V

def test_eh_float():
    assert V.eh_float('10')
    assert V.eh_float('10,5')
    assert V.eh_float('10.5')
    assert not V.eh_float('x')

def test_eh_int():
    assert V.eh_int('10')
    assert not V.eh_int('10.5')
    assert not V.eh_int('x')

def test_faixa():
    assert V.faixa_0a100(0)
    assert V.faixa_0a100(100)
    assert not V.faixa_0a100(-1)
    assert not V.faixa_0a100(101)

def test_data():
    assert V.eh_data_ymd('2025-10-14')
    assert not V.eh_data_ymd('14/10/2025')
