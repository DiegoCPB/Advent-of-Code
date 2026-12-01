# -*- coding: utf-8 -*-
"""
Created on 2026-12-01 20:02:00 UTC+01:00

@author: DiegoCPB
"""

def identify_IDs(filepath):
    IDs = {}
    result = 1
    with open(filepath,'r') as file:
        for line in file:
            if line.rstrip():
                ID = int(line)
                IDs[ID] = IDs.get(ID,0) + 1
    IDs = sorted(IDs.items(), key=lambda x: x[-1], reverse=True)
    for i in range(3):
        result *= IDs[i][0]
    return result

if __name__ == "__main__":
    filepath = 'inputs/day1.txt'
    print(identify_IDs(filepath))