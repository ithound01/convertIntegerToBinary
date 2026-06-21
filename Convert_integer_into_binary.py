num = 4

def convertIntToBinary(num):
    # repeatedly divide the num by 2, and take the integer part
    result = ""
    while num != 0:
        reminder = num % 2
        num = num // 2
        result = str(reminder) + result
    return result



def convertFractionToBinary(num):
    # repeatedly multiply by 2
    result = ""
    fraction = num * 2
    seen = set() # for checking if there is infinite repeating remaining fraction
    while fraction != 0:
        digit = int(fraction // 1) # take the digit
        print(f"Digit: {digit}")

        result = result + str(digit)

        fraction = round((fraction-digit), 10) #find remaining fraction, avoid floating-point precision situation
        print(f"Remaining fraction: {fraction}")

        if fraction in seen:
            result = result + "..."
            break
        else: 
            seen.add(fraction) 
            fraction = fraction * 2 #repeatedly multiply by 2

    return result

print(convertFractionToBinary(0.2))