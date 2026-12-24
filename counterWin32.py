import ctypes

kernel32 = ctypes.WinDLL('kernel32')

# BOOL QueryPerformanceCounter(LARGE_INTEGER *lpPerformanceCount);
# BOOL QueryPerformanceFrequency(LARGE_INTEGER *lpFrequency);

# typedef union _LARGE_INTEGER {
#  struct {
#    DWORD LowPart;
#    LONG  HighPart;
#  } DUMMYSTRUCTNAME;
#  struct {
#    DWORD LowPart;
#    LONG  HighPart;
#  } u;
#  LONGLONG QuadPart;
# } LARGE_INTEGER;

def performance():
    counter = kernel32.QueryPerformanceCounter
    counter.argtypes = [ctypes.c_void_p]
    counter.restype = ctypes.c_int
    large = ctypes.c_longlong()
    counter(ctypes.byref(large))
    return large.value

def get_frequency():
    frequency = kernel32.QueryPerformanceFrequency
    frequency.argtypes = [ctypes.c_void_p]
    frequency.restype = ctypes.c_int
    large = ctypes.c_longlong()
    frequency(ctypes.byref(large))
    return large.value

tick = get_frequency()

s = performance()
print("hello")
e = performance()

print(((e - s) / tick) * (10**9))
