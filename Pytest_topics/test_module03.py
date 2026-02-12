class Testtype:
    def test_type(self):
        assert type(1) == int
        assert type(True) == bool
    def test_floats(self):
        assert type(1.34)== float
    def test_strs(self):
        assert str.upper("python")=='PYTHON'
        assert str.split("python is simple") ==['python','is','simple']
        assert ("python")[::-1] == "nohtyp"