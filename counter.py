import ctypes
from ctypes import Structure, POINTER

user32 = ctypes.WinDLL('user32')
kernel32 = ctypes.WinDLL('kernel32')

def performance():
    counter = kernel32.QueryPerformanceCounter
    counter.argtypes = [ctypes.POINTER(ctypes.c_longlong)]
    counter.restype = ctypes.c_int
    large = ctypes.c_longlong()
    counter(ctypes.byref(large))
    return large.value

def get_frequency():
    frequency = kernel32.QueryPerformanceFrequency
    frequency.argtypes = [ctypes.POINTER(ctypes.c_longlong)]
    frequency.restype = ctypes.c_int
    large = ctypes.c_longlong()
    frequency(ctypes.byref(large))
    return large.value

tick = get_frequency()

s = performance()
print("hello")
e = performance()

print(((e - s) / tick) * (10**9))
