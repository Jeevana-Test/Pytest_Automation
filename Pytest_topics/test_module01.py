def cal(a,b):
    total=a +b
    diff=a-b
    mul =a *b
    return total,diff,mul
def test_cal():
    total,diff,mul = cal(4,2)
    assert total == 6
    assert diff == 2
    assert mul ==8


def test_div():
    assert 10/2 == 0
    assert 10//2 == 5.0

def test_square():
    assert 5*5==25
    assert 6*6==36