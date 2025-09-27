def is_power_2(n): 
    if n == 0: 
        return False 
    if n == 1: 
        return True 
    if n % 2 == 0: 
        return is_power_2(n / 2) 
    
    return False
number = int(input("Enter a number: ")) 
if is_power_2(number): 
    print(f"{number} is a power of 2") 

else: 
    print(f"{number} is not a power of 2") 
    