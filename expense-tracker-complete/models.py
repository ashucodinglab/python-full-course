# The plan for every entry in the tracker
from abc import ABC, abstractmethod


class Transaction(ABC):
    def __init__(self, id, name, amount, category, date):
        self.id = id
        self.name = name
        self.amount = amount 
        self.category = category
        self.date = date 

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
