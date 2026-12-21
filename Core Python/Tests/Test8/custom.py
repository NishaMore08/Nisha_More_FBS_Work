class CustomError(Exception):

    def __init__(self,n):
        self.n=n
    def __str__(self):
        return 'Entered number is negative'
