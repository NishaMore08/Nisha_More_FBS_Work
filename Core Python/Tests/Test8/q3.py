try:
    with open('word.txt','r+') as f:
        data=f.read()
        words=data.split()
        print('Word Count:',len(words))
        
except Exception as e:
    print(e)