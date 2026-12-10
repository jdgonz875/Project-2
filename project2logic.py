import csv
import os

from PyQt6.QtWidgets import *
from project2gui import *

class Logic(QMainWindow, Ui_ChristmasBudgetPlanner):
    def __init__(self):
        super().__init__()
        self.name= None
        self.amount = None
        self.nameDict = {}
        self.setupUi(self)

        self.labelError.setVisible(False)
        self.labelError.setStyleSheet("color: red")
        
        self.create_dict()

        self.inputDropName.addItems(list(self.nameDict.keys()))
        self.inputDropName.setCurrentText("")

        self.buttonAdd.clicked.connect(lambda: self.add())
        self.buttonSubtract.clicked.connect(lambda: self.subtract())

    def create_dict(self) -> None:
        file_exists = os.path.exists("budget.csv") and os.path.getsize("budget.csv") > 0

        with open("budget.csv", "a", newline="") as csvfile:
            budget = csv.writer(csvfile)

            if not file_exists:
                budget.writerow(["Name", "Amount", "Total"])

        with open("budget.csv", "r") as csvfile:
            budget = csv.reader(csvfile)
            next(budget,None)
            for row in budget:
                if row[0] not in self.nameDict:
                    self.nameDict[row[0]] = [row[1]]
                else:
                    self.nameDict[row[0]].append(row[1])
            self.display_total()


    def add (self):
        self.name = self.inputDropName.currentText().strip().capitalize()
        self.amount = self.inputAmount.value()

        if self.name not in self.nameDict:
            if len(self.nameDict.keys()) == 10:
                self.labelError.setText(f"Max Amount of Recipients Reached")
                self.labelError.setVisible(True)
            else:
                with open("budget.csv", "a", newline="") as csvfile:
                    budget = csv.writer(csvfile)
                    budget.writerow([self.name, self.amount])

                self.create_dict()
                self.display_total()
                self.inputDropName.setCurrentText("")
                self.inputAmount.clear()
                self.labelError.setVisible(False)
        else:
            with open("budget.csv", "a", newline="") as csvfile:
                budget = csv.writer(csvfile)
                budget.writerow([self.name, self.amount])

            self.create_dict()
            self.display_total()
            self.inputDropName.setCurrentText("")
            self.inputAmount.clear()
            self.labelError.setVisible(False)



    def subtract (self):
        self.name = self.inputDropName.currentText().strip().capitalize()
        self.amount = -abs(self.inputAmount.value())

        if len(self.nameDict.keys()) == 10:
            self.labelError.setText(f"Max Amount of Recipients Reached")
            self.labelError.setVisible(True)
        elif self.name not in self.nameDict:
            self.labelError.setText(f"Recipient not listed")
            self.labelError.setVisible(True)
        else:
            with open("budget.csv", "a", newline="") as csvfile:
                budget = csv.writer(csvfile)
                budget.writerow([self.name, self.amount])

            self.create_dict()
            self.display_total()
            self.inputDropName.setCurrentText("")
            self.inputAmount.clear()
            self.labelError.setVisible(False)

    def display_total(self):
        

        for row, (key, values) in enumerate(self.nameDict.items()):
            name = QtWidgets.QTableWidgetItem(str(key))
            calc_total = str(sum(float(item) for item in values))
            total = QtWidgets.QTableWidgetItem(calc_total)

            self.tableNamesTotals.setItem(row, 0, name)
            self.tableNamesTotals.setItem(row, 1, total)


    def remove_name(self):
        pass

'''
    def check_name(self):
        self.name = self.inputDropName.currentText().strip().capitalize()

        with open("budget.csv", "r") as csvfile:
            budget = csv.reader(csvfile)

            for row in budget:
                self.nameDict.add(row[0])
'''

