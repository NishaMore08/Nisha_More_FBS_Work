class Book:
    dict={}
    def addBook(self):
        bk=None
        id=int(input('Enter book id:'))
        if id in Book.dict:
            print(f'{id} already exists')
        else:
            name=input('Enter book name:')
            price=int(input('Enter price:'))
            author=input('Enter author name:')
            Book.dict[id]=id,name,price,author
            print('Book added successfully..')
        
    def deleteBook(self): #by id
        id=int(input('Enter book id:'))
        if id in Book.dict:
            print('Book deleted successfully')
            del Book.dict[id]
        else:
            print(f'Book with {id} does not exist')
        
    def display(self):
        if not dict:
            print('Book does not exit')
        else:
            for key,value in Book.dict.items():
                print(f'{value}')

    def searchBook(self): #by id
        id=int(input('Enter book id:'))
        if id in Book.dict:
            print(Book.dict[id])
        else:
            print('Book is not present')
