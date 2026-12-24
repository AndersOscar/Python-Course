"""
Project started: 2026-12-24
A project where i sort out who to sign on the game football manager where you are a manager of a football team.


"""
import pandas as pd


def main_menu():
    return "main menu"


def access(): #selects the table of all first division leagues women and men.
    return "hej"



with open(r"c:\Users\oande\Documents\Sports Interactive\Football Manager 27\data exports\Export_2026-12-24_153917.csv", "r") as file:
    data = file.read()
    print(data)


        


print(main_menu())
print(access())