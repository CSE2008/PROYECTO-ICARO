import math

class ndarray(list):
    def __init__(self, data, dtype=float):
        if isinstance(data, (int, float, bool)):
            data = [data]
        super().__init__([dtype(x) for x in data])
        self.dtype = dtype

    @property
    def ndim(self):
        return 1

    @property
    def shape(self):
        return (len(self),)

    @property
    def size(self):
        return len(self)

    def __getitem__(self, item):
        res = super().__getitem__(item)
        if isinstance(item, slice):
            return ndarray(res, dtype=self.dtype)
        return res

    def __setitem__(self, item, value):
        if isinstance(item, slice):
            if isinstance(value, (list, tuple, ndarray)):
                super().__setitem__(item, [self.dtype(x) for x in value])
            else:
                length = len(range(*item.indices(len(self))))
                super().__setitem__(item, [self.dtype(value)] * length)
        else:
            super().__setitem__(item, self.dtype(value))

    def _op(self, other, func, res_dtype=None):
        dt = res_dtype if res_dtype is not None else self.dtype
        if isinstance(other, (list, tuple, ndarray)):
            return ndarray([func(a, b) for a, b in zip(self, other)], dtype=dt)
        return ndarray([func(a, other) for a in self], dtype=dt)

    def _rop(self, other, func, res_dtype=None):
        dt = res_dtype if res_dtype is not None else self.dtype
        return ndarray([func(other, a) for a in self], dtype=dt)

    def __add__(self, other): return self._op(other, lambda a, b: a + b)
    def __radd__(self, other): return self._rop(other, lambda a, b: a + b)
    def __sub__(self, other): return self._op(other, lambda a, b: a - b)
    def __rsub__(self, other): return self._rop(other, lambda a, b: a - b)
    def __mul__(self, other): return self._op(other, lambda a, b: a * b)
    def __rmul__(self, other): return self._rop(other, lambda a, b: a * b)
    def __truediv__(self, other): return self._op(other, lambda a, b: a / b, float)
    def __rtruediv__(self, other): return self._rop(other, lambda a, b: a / b, float)
    def __pow__(self, other): return self._op(other, lambda a, b: a ** b)
    def __neg__(self): return ndarray([-a for a in self], dtype=self.dtype)

    def __lt__(self, other): return self._op(other, lambda a, b: a < b, bool)
    def __le__(self, other): return self._op(other, lambda a, b: a <= b, bool)
    def __gt__(self, other): return self._op(other, lambda a, b: a > b, bool)
    def __ge__(self, other): return self._op(other, lambda a, b: a >= b, bool)
    def __eq__(self, other): return self._op(other, lambda a, b: a == b, bool)
    def __ne__(self, other): return self._op(other, lambda a, b: a != b, bool)

def array(data, dtype=float):
    return ndarray(data, dtype=dtype)

def asarray(data, dtype=float):
    if isinstance(data, ndarray) and data.dtype == dtype:
        return data
    return ndarray(data, dtype=dtype)

def linspace(start, stop, num):
    if num <= 0:
        return ndarray([], dtype=float)
    if num == 1:
        return ndarray([float(start)], dtype=float)
    step = (stop - start) / (num - 1)
    return ndarray([start + i * step for i in range(num)], dtype=float)

def empty_like(arr):
    a = asarray(arr)
    return ndarray([0.0] * len(a), dtype=a.dtype)

def isfinite(arr):
    if isinstance(arr, (list, tuple, ndarray)):
        return ndarray([math.isfinite(x) for x in arr], dtype=bool)
    return math.isfinite(arr)

def all(arr):
    if isinstance(arr, (list, tuple, ndarray)):
        return __builtins__['all'](arr) if isinstance(__builtins__, dict) else __builtins__.all(arr)
    return bool(arr)

def any(arr):
    if isinstance(arr, (list, tuple, ndarray)):
        return __builtins__['any'](arr) if isinstance(__builtins__, dict) else __builtins__.any(arr)
    return bool(arr)

def diff(arr):
    a = asarray(arr)
    return ndarray([a[i + 1] - a[i] for i in range(len(a) - 1)], dtype=a.dtype)

def sum(arr):
    if isinstance(arr, (list, tuple, ndarray)):
        return __builtins__['sum'](arr) if isinstance(__builtins__, dict) else __builtins__.sum(arr)
    return arr

def max(arr):
    if isinstance(arr, (list, tuple, ndarray)):
        return __builtins__['max'](arr) if isinstance(__builtins__, dict) else __builtins__.max(arr)
    return arr

def dot(a, b):
    return float(sum([x * y for x, y in zip(a, b)]))

def sqrt(arr):
    if isinstance(arr, (list, tuple, ndarray)):
        return ndarray([math.sqrt(x) for x in arr], dtype=float)
    return math.sqrt(arr)

def interp(x, xp, fp):
    def _interp_one(val):
        if val <= xp[0]:
            return float(fp[0])
        if val >= xp[-1]:
            return float(fp[-1])
        for i in range(len(xp) - 1):
            if xp[i] <= val <= xp[i + 1]:
                t = (val - xp[i]) / (xp[i + 1] - xp[i])
                return float(fp[i] + t * (fp[i + 1] - fp[i]))
        return float(fp[-1])

    if isinstance(x, (list, tuple, ndarray)):
        return ndarray([_interp_one(v) for v in x], dtype=float)
    return _interp_one(x)

def trapezoid(y, x=None, dx=1.0):
    total = 0.0
    if x is None:
        for i in range(len(y) - 1):
            total += (y[i] + y[i + 1]) * dx / 2.0
    else:
        for i in range(len(x) - 1):
            total += (y[i] + y[i + 1]) * (x[i + 1] - x[i]) / 2.0
    return float(total)

trapz = trapezoid

def isclose(a, b, rtol=1e-05, atol=1e-08):
    return abs(a - b) <= (atol + rtol * abs(b))