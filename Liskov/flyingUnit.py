import Liskov.birdUnit

class FlyingUnit(Liskov.birdUnit.BirdUnit):

    @staticmethod
    def fly():
        print('Flying')