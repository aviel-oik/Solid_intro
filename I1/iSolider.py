from abc import ABC, abstractmethod

class ISoldier(ABC):
    pass





class Can_Shoot(ISoldier):

    @staticmethod
    def shoot(self):
        print("I shoot")





class Can_navigate(ISoldier):

    @staticmethod
    def navigate():
        print("I navigate")




class Can_callAirSupport(ISoldier):

    @staticmethod
    def callAirSupport():
        print("I call air support")



class Infantry(Can_Shoot, Can_navigate):
    pass


class ForwardObserver(Can_Shoot, Can_callAirSupport):
    pass


class Pilot(Can_callAirSupport, Can_navigate):
    pass

