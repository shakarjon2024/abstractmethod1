## 1
from abc import ABC, abstractmethod

class Shartnoma(ABC):

    @abstractmethod
    def imzolash(self):
        pass

    @abstractmethod
    def bekor_qilish(self):
        pass


class MehnatShartnomasi(Shartnoma):

    def imzolash(self):
        print("Mehnat shartnomasi imzolandi")

    def bekor_qilish(self):
        print("Mehnat shartnomasi bekor qilindi")


class IjaraShartnomasi(Shartnoma):

    def imzolash(self):
        print("Ijara shartnomasi imzolandi")

    def bekor_qilish(self):
        print("Ijara shartnomasi bekor qilindi")




## 2
from abc import ABC, abstractmethod

class Shartnoma(ABC):

    @abstractmethod
    def imzolash(self):
        pass


class MehnatShartnomasi(Shartnoma):

    def imzolash(self):
        print("Mehnat shartnomasi imzolandi")


sh = MehnatShartnomasi()
sh.imzolash()



## 3
from abc import ABC, abstractmethod

class Shartnoma(ABC):

    @abstractmethod
    def bekor_qilish(self):
        pass


class IjaraShartnomasi(Shartnoma):
    def bekor_qilish(self):
        print("Ijara shartnomasi bekor qilindi")


class SavdoShartnomasi(Shartnoma):
    def bekor_qilish(self):
        print("Savdo shartnomasi bekor qilindi")



## 4
from abc import ABC, abstractmethod

class Shartnoma(ABC):

    def __init__(self, mijoz):
        self.mijoz = mijoz

    @abstractmethod
    def malumot(self):
        pass


class MehnatShartnomasi(Shartnoma):
    def malumot(self):
        print(f"Mijoz: {self.mijoz}")




## 5
from abc import ABC, abstractmethod

class Shartnoma(ABC):

    @abstractmethod
    def imzolash(self):
        pass

    @abstractmethod
    def tekshirish(self):
        pass


class IjaraShartnomasi(Shartnoma):

    def imzolash(self):
        print("Imzolandi")

    def tekshirish(self):
        print("Tekshirildi")
