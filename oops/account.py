# -*- coding: utf-8 -*-
"""
Created on Sat Oct 11 18:25:14 2025

@author: Nil
"""

# account.py
""" Account class definition"""
from decimal import Decimal

class Account:
    """ Account class for maintaining the bank account balance """
    
    def __init__(self, name, balance):
        """Initialize an account object."""
        # If the balance is less than zero raise an exception which is ValueError
        if balance < Decimal('0.00'):
            raise ValueError('Initial balance must be >= to 0.00')
            
        self.name = name
        self.balance = balance
    
    def deposit(self, amount):
        """Deposit money to the account"""
        # If the amount being deposited is less than 0.00, raise an exception which is ValueError
        if amount < Decimal('0.00'):
            raise ValueError('Amount must be positive.')
        self.balance += amount
        print(f'Deposited {amount} to your account. Your new balance is = {self.balance}')
    
    def withdraw(self, amount):
        """ Withdraw money from the account"""
        if amount < Decimal('0.00'):
            raise ValueError('For withdrwal the amount must be positive')
        elif amount > self.balance:
            raise ValueError('Insufficient funds in the account.')
        self.balance -= amount
        
        print(f'Withdrew {amount} from your account. Your new balance is = {self.balance}')