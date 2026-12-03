class SYMARKS:
    totalMarks=0

    def __init__(self,Computer_Total,Maths_Total,Electronics_Total):
        self.Computer_Total=Computer_Total
        self.Maths_Total=Maths_Total
        self.Electronics_Total=Electronics_Total

    def TheoryMarks(self):
        SYMARKS.totalMarks=self.Computer_Total+self.Maths_Total+self.Electronics_Total
        return SYMARKS.totalMarks

