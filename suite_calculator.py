#suite calculator
import math
suite_type = input('Enter suite type (arithmetic/geometric): ')
match suite_type:
    case 'arithmetic':
        u1_known = input('Is the first term (u1) known? (yes/no): ')
        if u1_known.lower() == 'yes':
            u1 = float(input('Enter the first term (u1): '))

        r_known = input('Is the common difference (r) known? (yes/no): ')
        if r_known.lower() == 'yes':
            r = float(input('Enter the common difference (r): '))

        n_known = input('Is the number of terms (n) known? (yes/no): ')
        if n_known.lower() == 'yes':
            n = int(input('Enter the number of terms (n): '))

        un_known = input('Is the nth term (un) known? (yes/no): ')
        if un_known.lower() == 'yes':
            un = float(input('Enter the nth term (un): '))

        up_known = input('Is the pth term (up) known? (yes/no): ')
        if up_known.lower() == 'yes':
            p = int(input('Enter the term position (p): '))
            up = float(input('Enter the pth term (up): '))

        sum_known = input('Is the sum of n terms (Sn) known? (yes/no): ')
        if sum_known.lower() == 'yes':
            Sn = float(input('Enter the sum of n terms (Sn): '))
        
        operation = input('What do you want to calculate? (u1/r/n/un/up/Sn): ')
        match operation:
            case 'u1':
                if 'un' in locals() and 'r' in locals() and 'n' in locals():
                    u1 = un - (n - 1) * r
                    print(f'The first term (u1) is: {u1}')
                elif 'up' in locals() and 'r' in locals() and 'p' in locals():
                    u1 = up - (p - 1) * r
                    print(f'The first term (u1) is: {u1}')
                else:
                    print('Insufficient data to calculate u1.')
            case 'r':
                if 'un' in locals() and 'u1' in locals() and 'n' in locals():
                    r = (un - u1) / (n - 1)
                    print(f'The common difference (r) is: {r}')
                elif 'up' in locals() and 'u1' in locals() and 'p' in locals():
                    r = (up - u1) / (p - 1)
                    print(f'The common difference (r) is: {r}')
                else:
                    print('Insufficient data to calculate r.')
            case 'n':
                if 'un' in locals() and 'u1' in locals() and 'r' in locals():
                    n = ((un - u1) / r) + 1
                    print(f'The number of terms (n) is: {n}')  
                else:
                    print('Insufficient data to calculate n.')
            case 'un':
                if 'u1' in locals() and 'r' in locals() and 'n' in locals():
                    un = u1 + (n - 1) * r
                    print(f'The nth term (un) is: {un}')
                else:
                    print('Insufficient data to calculate un.')
            case 'up':
                if 'u1' in locals() and 'r' in locals() and 'p' in locals():
                    up = u1 + (p - 1) * r
                    print(f'The pth term (up) is: {up}')   
                else:
                    print('Insufficient data to calculate up.')
            case 'Sn':
                if 'n' in locals() and 'u1' in locals() and 'r' in locals():
                    Sn = (n / 2) * (2 * u1 + (n - 1) * r)
                    print(f'The sum of n terms (Sn) is: {Sn}') 
                elif 'n' in locals() and 'u1' in locals() and 'un' in locals():
                    Sn = (n / 2) * (u1 + un)
                    print(f'The sum of n terms (Sn) is: {Sn}') 
                else:
                    print('Insufficient data to calculate Sn.')
    case 'geometric':
        u1_known = input('Is the first term (u1) known? (yes/no): ')
        if u1_known.lower() == 'yes':
            u1 = float(input('Enter the first term (u1): '))
        r_known = input('Is the common ratio (q) known? (yes/no): ')
        if r_known.lower() == 'yes':
            r = float(input('Enter the common ratio (q): '))
        n_known = input('Is the number of terms (n) known? (yes/no): ')
        if n_known.lower() == 'yes':
            n = int(input('Enter the number of terms (n): '))
        un_known = input('Is the nth term (un) known? (yes/no): ')
        if un_known.lower() == 'yes':
            un = float(input('Enter the nth term (un): '))
        up_known = input('Is the pth term (up) known? (yes/no): ')
        if up_known.lower() == 'yes':
            p = int(input('Enter the term position (p): '))
            up = float(input('Enter the pth term (up): '))            
        sum_known = input('Is the sum of n terms (Sn) known? (yes/no): ')
        if sum_known.lower() == 'yes':
            Sn = float(input('Enter the sum of n terms (Sn): '))
        operation = input('What do you want to calculate? (u1/q/n/un/up/Sn): ')
        match operation:
            case 'u1':
                if 'un' in locals() and 'r' in locals() and 'n' in locals():
                    u1 = un / (r ** (n - 1))
                    print(f'The first term (u1) is: {u1}')
                else:
                    print('Insufficient data to calculate u1.')
            case 'q':
                if 'un' in locals() and 'u1' in locals() and 'n' in locals():
                    r = (un / u1) ** (1 / (n - 1))
                    print(f'The common ratio (q) is: {r}')
                else:
                    print('Insufficient data to calculate q.')
            case 'n':
                if 'un' in locals() and 'u1' in locals() and 'r' in locals():
                    n = (math.log(un / u1)) / (math.log(r)) + 1
                    print(f'The number of terms (n) is: {n}')  
                else:
                    print('Insufficient data to calculate n.')
            case 'un':
                if 'u1' in locals() and 'r' in locals() and 'n' in locals():
                    un = u1 * (r ** (n - 1))
                    print(f'The nth term (un) is: {un}')
                else:
                    print('Insufficient data to calculate un.')
            case 'up':
                if 'u1' in locals() and 'r' in locals() and 'p' in locals():
                    up = u1 * (r ** (p - 1))
                    print(f'The pth term (up) is: {up}')
                else:
                    print('Insufficient data to calculate up.')
            case 'Sn':
                if 'u1' in locals() and 'r' in locals() and 'n' in locals():
                    if r != 1:
                        Sn = u1 * (1 - r ** n) / (1 - r)
                    else:
                        Sn = n * u1
                    print(f'The sum of n terms (Sn) is: {Sn}') 
                else:
                    print('Insufficient data to calculate Sn.')
    case _:
        print('Invalid suite type entered.')
    
        
