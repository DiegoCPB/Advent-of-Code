# -*- coding: utf-8 -*-
"""
Created on Wed Dec 02 19:50:48 2026

@author: DiegoCPB
"""

def travel_distance(filepath):
    pattern = "roygbv"
    N = len(pattern)
    count = {char: 0 for char in pattern}
    with open(filepath,'r') as file:
        program = file.readline().strip()
        for char in program:
            count[char] += 1
    distance = 0
    c_idx = 0
    for idx in range(0, -N, -1):
        char = pattern[idx]
        if count[char]:
            distance += N*count[char] - (c_idx - idx)
            c_idx = idx 
    return distance

if __name__ == "__main__":
    filepath = 'inputs/day2.txt'
    print(travel_distance(filepath))