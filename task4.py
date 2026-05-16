class Prints:
    def printable(self, document):
        raise NotImplementedError

class Scans:
    def scannable(self):
        raise NotImplementedError

class Faxable:
    def fax(self):
        raise NotImplementedError

class Copyable:
    def copy(self):
        raise NotImplementedError
        
class SimplePrinter(Prints):
    def printable(self, document):
        print(f"Printing: {document}")

class MultiFunctionDevice(Copyable, Faxable, Scans, Prints):
    def printable(self, document):
        print(f"Printing: {document}")

    def scannable(self):
        print('отсканировал')

    def fax(self):
        print('FAX WORKED')

    def copy(self):
        print('СКОПИРОВАЛ')
        
sp = SimplePrinter()
mp = MultiFunctionDevice()

sp.printable('doc')
mp.printable('DOC')
mp.copy()
mp.fax()
mp.scannable()
