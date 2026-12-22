def hitung(n):
    if n <= 1:
      return n + 1
    if n % 2 == 0:
      return hitung(n // 2) + hitung(n - 2)
      return hitung(n - 1) + hitung(n - 3)   

print(hitung(7)) 
