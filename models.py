"""R1-R8 teaching domain. Prices are stored in integer sen."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from math import ceil
import re

class HubError(Exception): pass
class ValidationError(HubError): pass
class StockError(HubError): pass
class AccessDenied(HubError): pass

@dataclass
class Stall:
    id:int
    name:str
    category:str
    def label(self): return self.name

class MenuItem:
    currency='RM'
    def __init__(self,id,name,price_sen,stock,stall_id):
        self.id=id;self.name=name;self.stall_id=stall_id
        self.price_sen=price_sen;self.stock=stock
    @property
    def price_sen(self):return self._price_sen
    @price_sen.setter
    def price_sen(self,v):
        if not isinstance(v,int) or v<0:raise ValidationError('Price must be non-negative integer sen')
        self._price_sen=v
    @property
    def stock(self):return self._stock
    @stock.setter
    def stock(self,v):
        if not isinstance(v,int) or v<0:raise ValidationError('Stock must be non-negative integer')
        self._stock=v
    @classmethod
    def from_row(cls,row):return cls(row['id'],row['name'],row['price_sen'],row['stock'],row['stall_id'])
    @staticmethod
    def money(sen):return f'RM {sen/100:.2f}'

@dataclass
class BasketLine:
    item:MenuItem
    quantity:int
    def subtotal(self):return self.item.price_sen*self.quantity

class Basket:
    def __init__(self):self.lines=[]
    def add(self,item,quantity=1):
        if quantity<1:raise ValidationError('Quantity must be positive')
        self.lines.append(BasketLine(item,quantity))
    def subtotal(self):return sum(line.subtotal() for line in self.lines)

class Fulfillment(ABC):
    @abstractmethod
    def fee(self):pass
    @abstractmethod
    def instructions(self):pass
class SelfCollect(Fulfillment):
    def fee(self):return 0
    def instructions(self):return 'Collect at the named stall counter after READY.'
class TableDelivery(Fulfillment):
    def __init__(self,table):
        if not isinstance(table,int) or not 1<=table<=80:raise ValidationError('Table must be 1–80')
        self.table=table
    def fee(self):return 100
    def instructions(self):return f'Deliver to table {self.table}.'

class PaymentMethod(ABC):
    @abstractmethod
    def label(self):pass
    @abstractmethod
    def confirm(self,amount_sen):pass
class DemoQRPayment(PaymentMethod):
    def label(self):return 'Demo QR'
    def confirm(self,amount_sen):return {'paid':True,'mode':'SIMULATED_QR','amount_sen':amount_sen}
class DemoCardPayment(PaymentMethod):
    def label(self):return 'Demo card'
    def confirm(self,amount_sen):return {'paid':True,'mode':'SIMULATED_CARD','amount_sen':amount_sen}
class CounterPayment(PaymentMethod):
    def label(self):return 'Pay at counter'
    def confirm(self,amount_sen):return {'paid':False,'mode':'COUNTER_PENDING','amount_sen':amount_sen}

class LoyaltyPolicy:
    @staticmethod
    def points_for(sen):return (sen//1500)*10
    @classmethod
    def voucher_discount(cls,points):return 500 if points>=50 else 0

class StudentVoucherPolicy:
    """Student voucher rule: the student ID card number must be entered first."""
    VALUE_SEN=500          # RM5 demonstration value (change here to adjust)
    @staticmethod
    def normalise(student_id):
        sid=str(student_id or '').strip().upper()
        if not sid:raise ValidationError('Enter your student ID card number first')
        if not re.fullmatch(r'[A-Z0-9]{5,15}',sid):raise ValidationError('Student ID must be 5-15 letters or numbers')
        return sid
    @classmethod
    def voucher_value(cls):return cls.VALUE_SEN
