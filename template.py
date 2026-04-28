''''
 IERG 1080B Introduction to Python for Engineering Applications

 I declare that the assignment here submitted is original
 except for source material explicitly acknowledged,
 and that the same or closely related material has not been
 previously submitted for another course.
 I also acknowledge that I am aware of University policy and
 regulations on honesty in academic work, and of the disciplinary
 guidelines and procedures applicable to breaches of such
 policy and regulations, as contained in the website.

 University Guideline on Academic Honesty:
   http://www.cuhk.edu.hk/policy/academichonesty/

 Student Name : XIE LICHENG
 Student ID   : 1155246441
 Class/Section: IERG 1080 B
 Date         : APR 15 2026
'''

# TODO: Add/Modify imports if necessary. You shall only use: 
# numpy, pandas, matplotlib, seaborn, scipy, and the built-in Python modules. 
# Consult the teaching team if you need to use other modules/libraries.
import numpy as py
import matplotlib.pyplot as plt
import pandas as pd
from pandas import Series, DataFrame

# TODO: Task 1
def preprocess() -> list[DataFrame]:
    pass

# TODO: Task 2

def monthlyAvg(df: DataFrame) -> DataFrame:
    pass

def quarterlyAvg(df: DataFrame) -> DataFrame:
    pass

def maxRFDay(df: DataFrame) -> tuple[str, float]:
    pass

def maxRFAllYear(df: DataFrame, date : bool = False) -> list[float] | list[tuple[str, float]]:
    pass

def maxRFAllMonth(df: DataFrame, date : bool = False) -> list[float] | list[tuple[str, float]]:
    pass

def numColdDays(df: DataFrame) -> list[int]:
    pass

def numHotDays(df: DataFrame) -> list[int]:
    pass

if __name__ == "__main__":
    # TODO: feel free to add code here
    pass