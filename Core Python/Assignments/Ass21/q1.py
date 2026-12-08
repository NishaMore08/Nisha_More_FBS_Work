try:
    n1=int(input('Enter number 1:'))
    n2=int(input('Enter number 2:'))
    op=input('Enter operator (+,-,*,/):')
    if op=='+':
        print(n1+n2)
    elif op=='-':
        print(n1-n2)
    elif op=='*':
        print(n1*n2)
    elif op=='/':
        print(n1/n2)
    else:
        raise Exception('Invalid Operator')
    
except ValueError as v:
    print('Invalid Number:',v)
except ZeroDivisionError as z:
    print('Zero division:',z)
except Exception as e:
    print('Exception:',e)