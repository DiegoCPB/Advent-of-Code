# -*- coding: utf-8 -*-
"""
Created on Wed Dec 02 19:22:22 2026

@author: DiegoCPB
"""

def travel_distance(filepath):
    pattern = "roygbv"
    map = {char: i for i, char in enumerate(pattern)}
    with open(filepath,'r') as file:
        program = file.readline().strip()
    distance = 0
    N = len(pattern)
    for char in program:
        idx = distance % N
        step = map[char] - idx + N*(map[char] <= idx)  
        distance += step
    return distance

if __name__ == "__main__":
    filepath = 'inputs/day2.txt'
    print(travel_distance(filepath))