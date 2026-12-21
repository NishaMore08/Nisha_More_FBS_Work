from custom import CustomError
try:
    n=int(input('Enter a number:'))
    if(n<0):
        raise CustomError(n)
    else:
        print(n)

except CustomError as c:
    print('Custom Exception:',c)

except Exception as e:
    print('Exception:',e)