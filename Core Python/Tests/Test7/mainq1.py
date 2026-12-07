from q1 import Book
def Menu():
    b=Book()
    while(True):
        print('1.Add Book')
        print('2.Delete book')
        print('3.Display all books')
        print('4.Search book')
        ch=int(input('Enter your choice:'))
        if ch==1:
            b.addBook()
        elif ch==2:
            b.deleteBook()
        elif ch==3:
            b.display()
        elif ch==4:
            b.searchBook()
        elif ch==5:
            print('Thank you') 
            break
        else:
            print('Invalid choice')

Menu()
        