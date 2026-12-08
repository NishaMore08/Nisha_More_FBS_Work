class Television:
    def __init__(self,model_no,screen_size,price):
        self.model_no=model_no
        self.screen_size=screen_size
        self.price=price

    def accept(self):
        self.model_no=int(input('Enter model no:'))
        self.screen_size=int(input('Enter screen size:'))
        self.price=int(input('Enter price:'))

        if(len(str(self.model_no))>4):
            raise Exception('More than 4 digits are entered')
            
        if((self.screen_size<12) or (self.screen_size>70)):
            raise Exception('Screen size is not acceptable')
            
        if((self.price<0) or (self.price>5000)):
            raise Exception('Price is not exceptable')
            
    def display(self):
        print(f'Model Number:{self.model_no} Screen size:{self.screen_size} Price:{self.price}')

def main():
    t=Television(210,34,2400)
    try:
        t.accept()
        t.display()
    except Exception as e:
        print('Exception:',e)
        t.model_no=0
        t.screen_size=0
        t.price=0
        t.display()

main()
    
            
        