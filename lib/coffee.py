#!/usr/bin/env python3

class Coffee:
    def __init__(self, size, status, price):
        self.size = size
        self.status = status
        self.price = price
    @property
    def size(self):
        return self._size
    
    @size.setter
    def size(self, value):
        if value in ['small', 'medium', 'large']:
            self._size = value
        else:
            print("Size must be 'small', 'medium', or 'large'.")

    def repair(self):
        print("This coffee has been repaired.")
        self.price += 1    