# CS3 Pair Assessment: Fare System
# Authors: (write your full names here)
# Section: 9-Sodium
from abc import ABC, abstractmethod

class Vehicle(ABC):
  def __init__(self, plate_number, capacity):
    self.__plate_number = plate_number
    self.__capacity = capacity
  def get_plate_number(self):
    return self.__plate_number
  def set_plate_number(self, plate_number):
    self.__plate_number = plate_number

  def get_capacity(self):
    return self.__capacity

  def set_capacity(self, capacity):
    if capacity > 0:
      self.__capacity = capacity
    else:
      print("Invalid capacity.")

class Tricycle(Vehicle):
  def __init__(self, plate_number, capacity, barangay):
    super().__init__(plate_number, capacity)
    self.__barangay = barangay
    
  def get_barangay(self):
    return self.__barangay
    
  def set_barangay(self, barangay):
    self.__barangay = barangay

  def compute_fare(self, distance_km):
    fare = 20
    if distance_km > 2:
      for i in range(distance_km - 2):
        fare += 5
    return fare

  def describe(self):
    print(f"Tricycle {self.get_plate_number()} | Barangay: {self.get_barangay()} | Capacity: {self.get_capacity()}")
    
