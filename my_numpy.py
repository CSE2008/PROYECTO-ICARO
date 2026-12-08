import math

class ndarray(list):
    def __init__(self, data, dtype=float):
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

    def _op(self, other, func):
        if isinstance(other, (list, tuple, ndarray)):
            return ndarray([func(a, b) for a, b in zip(self, other)])
        return ndarray([func(a, other) for a in self])

    def _rop(self, other, func):
        return ndarray([func(other, a) for a in self])

    def __add__(self, other): return self._op(other, lambda a, b: a + b)
    def __radd__(self, other): return self._rop(other, lambda a, b: a + b)
    def __sub__(self, other): return self._op(other, lambda a, b: a - b)
    def __rsub__(self, other): return self._rop(other, lambda a, b: a - b)
    def __mul__(self, other): return self._op(other, lambda a, b: a * b)
    def __rmul__(self, other): return self._rop(other, lambda a, b: a * b)
    def __truediv__(self, other): return self._op(other, lambda a, b: a / b)
    def __rtruediv__(self, other): return self._rop(other, lambda a, b: a / b)
    def __pow__(self, other): return self._op(other, lambda a, b: a ** b)
    def __lt__(self, other): return ndarray([a < other for a in self], dtype=bool)
    def __le__(self, other): return ndarray([a <= other for a in self], dtype=bool)
    def __gt__(self, other): return ndarray([a > other for a in self], dtype=bool)
    def __ge__(self, other): return ndarray([a >= other for a in self], dtype=bool)

def array(data, dtype=float):
    return ndarray(data, dtype=dtype)

def asarray(data, dtype=float):
    if isinstance(data, ndarray) and data.dtype == dtype:
        return data
    return ndarray(data, dtype=dtype)

def linspace(start, stop, num):
    if num <= 1:
        return ndarray([float(start)])
    step = (stop - start) / (num - 1)
    return ndarray([start + i * step for i in range(num)])

def empty_like(arr):
    return ndarray([0.0] * len(arr), dtype=arr.dtype)

def isfinite(arr):
    if isinstance(arr, (list, tuple, ndarray)):
        return ndarray([math.isfinite(x) for x in arr], dtype=bool)
    return math.isfinite(arr)

def all(arr):
    return __builtins__['all'](arr) if isinstance(__builtins__, dict) else __builtins__.all(arr)

def any(arr):
    return __builtins__['any'](arr) if isinstance(__builtins__, dict) else __builtins__.any(arr)

def diff(arr):
    return ndarray([arr[i+1] - arr[i] for i in range(len(arr)-1)])

def sum(arr):
    return __builtins__['sum'](arr) if isinstance(__builtins__, dict) else __builtins__.sum(arr)

def max(arr):
    return __builtins__['max'](arr) if isinstance(__builtins__, dict) else __builtins__.max(arr)

def dot(a, b):
    return float(sum([x * y for x, y in zip(a, b)]))

def sqrt(arr):
    return ndarray([math.sqrt(x) for x in arr])

def interp(x, xp, fp):
    if x <= xp[0]: return float(fp[0])
    if x >= xp[-1]: return float(fp[-1])
    for i in range(len(xp) - 1):
        if xp[i] <= x <= xp[i+1]:
            t = (x - xp[i]) / (xp[i+1] - xp[i])
            return float(fp[i] + t * (fp[i+1] - fp[i]))
    return float(fp[-1])

def trapezoid(y, x):
    total = 0.0
    for i in range(len(x) - 1):
        total += (y[i] + y[i+1]) * (x[i+1] - x[i]) / 2.0
    return float(total)

trapz = trapezoid

def isclose(a, b, rtol=1e-05, atol=1e-08):
    return abs(a - b) <= (atol + rtol * abs(b))