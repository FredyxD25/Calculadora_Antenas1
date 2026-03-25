import math

def Ac(A): return 1 / (A ** 2)
def Bc(A, B, phiA, phiB): return (-2 * math.cos(math.radians(phiA - phiB))) / (A * B)
def Cc(B): return 1 / (B ** 2)
def Fc(phiA, phiB): return -(math.sin(math.radians(phiA - phiB))) ** 2