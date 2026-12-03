class TYMARKS:
    totalExternal=0

    def __init__(self,Theory,Practical):
        self.Theory=Theory
        self.Practical=Practical

    def ExternalMarks(self):
        TYMARKS.totalExternal=self.Theory+self.Practical
        return TYMARKS.totalExternal
