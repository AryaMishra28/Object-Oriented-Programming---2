class emp:
    def __init__(self):
        print('employee object created')
    def __del__(self):
        print('employee object destroyed')
o1=emp()
del o1