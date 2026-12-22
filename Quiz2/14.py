def alpha(x):        
      return beta(x + 2) - 3
def beta(y):
      return gamma(y * 2)+ 1  
def gamma(z):       
      return z // 3 + z % 3   
  
hasil = alpha(4)  
print(hasil)
