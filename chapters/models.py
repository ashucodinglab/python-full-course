# The plan for every entry in the tracker
from abc import ABC, abstractmethod


class Transaction(ABC):
    def __init__(self, name, amount):
        self.name = name
        self.amount = amount 

    # a child without effect cannot create objects
    @abstractmethod
    def effect(self):
        pass 


class Expense(Transaction):
    def effect(self):
        return -self.amount


class Income(Transaction):
    def effect(self):
        return self.amount
