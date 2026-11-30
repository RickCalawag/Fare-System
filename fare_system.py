# CS3 Pair Assessment: Fare System
# Authors: (write your full names here)
# Section: 9-Sodium
from abc import ABC, abstractmethod

class Vehicle(ABC):
"""Abstract base class for every public vehicle."""
  def __init__(self, plate_number, capacity):
    self.__plate_number = plate_number
    self.__capacity = capacity
  def get_plate_number(self):
    return self.__plate_number
  def set_plate_number(self, plate_number):
    self.__plate_number = plate_number
