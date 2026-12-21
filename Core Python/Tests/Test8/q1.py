try:
    li=[2,4,1,7,9,5]
    ind=int(input('Enter index:'))
    i=0
    while(i<len(li)):
        if(ind==i):
            print('Element:',li[i])
            i+=1

except IndexError as index:
    print('Index Error:',index)
except Exception as e:
    print('Exception:',e)