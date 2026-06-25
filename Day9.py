# PYTHON VIRTUAL ENVIRONMENT COMMANDS activate

# python --version
# python -m venv venv
# .\venv\Scripts\activate.bat
# pip install numpy
# python Day8.py

import numpy as np
# 1d array
n = np.arange(11)
print(type(n))
print(n)
# TOTAL NUMBERS SHOULD BE MULTIPLE OR DIVIDEABLE 
# EX -- 12 CAN BE DIVIDED INTO 3 ROWS AND 4 COLUMNS
# 2d array
n = np.arange(12)
d = n.reshape(3,4)
print(type(d))
print(d)
# EX -- 24 CAN BE DIVIDED INTO 2 ROWS AND 3 COLUMNS AND 4 COLUMNS
# 3d array
n = np.arange(24)
d = n.reshape(2,3,4)
print(type(d))
print(d)

n = np.arange(12).reshape(3,4)
print(n)
print(n[0:4,:2])
print(n[0:4,2:4])
print(n[1:3,1:2])