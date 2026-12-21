try:
    li=[2,4,1,7,9,5]
    ind=int(input('Enter index:'))
    print('Element:',li[ind])

except IndexError as index:
    print('Index Error:',index)

except Exception as e:
    print('Exception:',e)