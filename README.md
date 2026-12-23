## Calling System Level Functions from various Languages
These are experiments about calling low level system functions

# counterWin32.py  
- Program measures the printing time in nanoseconds leveraging `ctypes` Python builtin library and `QueryPerformanceCounter` from `Win32 API`.

# HelloSDL3.asm  
- Assembly program(`Flat Assembler`) that manually writes Import Address Table & Export Address Table calls functions(`WIN64` calling convention) from  `SDL3.DLL`  `MSVCRT.DLL` `KERNEL32.DLL`

# HelloWindows.py
- Python script that creates a Win32 window and button using `cffi`.
- Requires writing all declarations with C Syntax as a Python string.  
<img width="536" height="294" alt="image" src="https://github.com/user-attachments/assets/a62dd12a-b7a6-431b-8da2-142e8e24fe5a" />  

# HelloSDL3.py
- Python script that creates a Win32 window `SDL3.dll`. Requires allocate all C style declarations with `ctypes`. 
<img width="797" height="244" alt="image" src="https://github.com/user-attachments/assets/23f09f0c-99b6-439d-82fc-7065beef263d" />  
