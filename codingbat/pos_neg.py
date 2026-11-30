# Given 2 int values, return True if one is negative and one is positive. 
# Except if the parameter "negative" is True, then return True only if both are negative.

def pos_neg(a, b, negative):
    if ((a < 0 and b < 0) and negative == True):
        return True  
    elif((a < 0 and b > 0) or (a > 0 and b < 0)) and negative == False:
        return True
    else:
        return False
      
      
print(pos_neg(1, -1, False))
print(pos_neg(-1, 1, False) )
print(pos_neg(-4, -5, True))
print(pos_neg(-4, 5, True))
print(pos_neg(-4, 5, False)) # False
print(pos_neg(-5, -5, True)) # True
