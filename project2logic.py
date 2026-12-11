import csv
import os

from PyQt6.QtWidgets import *
from project2gui import *

class Logic(QMainWindow, Ui_ChristmasBudgetPlanner):
    """
    A class that represents the events initiated by the user in the gui and managing the budget.csv.
    """
    def __init__(self) -> None:
        """
        Method to set up the initial interface, default values for nameDict, and initiate events.
        """
        super().__init__()
        self.nameDict = {}
        self.setupUi(self)

        self.labelError.setVisible(False)
        self.labelError.setStyleSheet("color: red")
        self.labelError.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        
        self.create_dict()

        self.inputDropName.setCurrentText("")

        self.buttonAdd.clicked.connect(lambda: self.add())
        self.buttonSubtract.clicked.connect(lambda: self.subtract())
        self.buttonRemoveSubmit.clicked.connect(lambda: self.remove_name())

    def create_dict(self) -> None:
        """
        Method to verify existence of or create budget.csv and use it to populate nameDict & update dropdown menu.
        """
        self.nameDict.clear()

        file_exists = os.path.exists("budget.csv") and os.path.getsize("budget.csv") > 0

        with open("budget.csv", "a", newline="") as csvfile:
            budget = csv.writer(csvfile)

            if not file_exists:
                budget.writerow(["Name", "Amount"])

        with open("budget.csv", "r") as csvfile:
            budget = csv.reader(csvfile)
            next(budget,None)
            for row in budget:
                if row[0] not in self.nameDict:
                    self.nameDict[row[0]] = [float(row[1])]
                else:
                    self.nameDict[row[0]].append(float(row[1]))
            self.inputDropName.clear()
            self.inputDropName.addItems(list(self.nameDict.keys()))
            self.display_total()


    def add (self) -> None:
        """
        Method to validate name and amount inputs, write data to budget.csv, and clear any errors when successful.
        """
        try:
            name = self.inputDropName.currentText().strip().capitalize()
            amount = self.inputAmount.value()

            if name == "":
                raise ValueError(f"Please enter Name")
            if name not in self.nameDict:
                if len(self.nameDict.keys()) == 10:
                    raise ValueError(f"Max Amount of Recipients Reached")
                else:
                    with open("budget.csv", "a", newline="") as csvfile:
                        budget = csv.writer(csvfile)
                        budget.writerow([name, amount])

                    self.create_dict()
                    self.inputDropName.setCurrentText("")
                    self.inputAmount.setValue(0.0)
                    self.labelError.setVisible(False)
            else:
                with open("budget.csv", "a", newline="") as csvfile:
                    budget = csv.writer(csvfile)
                    budget.writerow([name, amount])

                self.create_dict()
                self.inputDropName.setCurrentText("")
                self.inputAmount.setValue(0.0)
                self.labelError.setVisible(False)
        except ValueError as e:
            self.labelError.setText(str(e))
            self.labelError.setVisible(True)


    def subtract (self) -> None:
        """
        Method to validate name and amount inputs, verify positive balance, write data to budget.csv,
        and clear any errors when successful.
        """
        try:
            name = self.inputDropName.currentText().strip().capitalize()
            amount = -(self.inputAmount.value())

            if (name not in self.nameDict) and (len(self.nameDict.keys()) == 10):
                raise ValueError(f"Max Amount of Recipients Reached")
            elif name not in self.nameDict:
                raise ValueError(f"Recipient not listed")
            else:
                individual_total = sum(self.nameDict[name])
                if (individual_total+amount) < 0:
                    raise ValueError(f"Amount Exceeds Balance")
                else:
                    with open("budget.csv", "a", newline="") as csvfile:
                        budget = csv.writer(csvfile)
                        budget.writerow([name, amount])

                    self.create_dict()
                    self.inputDropName.setCurrentText("")
                    self.inputAmount.setValue(0.0)
                    self.labelError.setVisible(False)
        except ValueError as e:
            self.labelError.setText(str(e))
            self.labelError.setVisible(True)

    def display_total(self) -> None:
        """
        Method to populate table in gui to display entered recipients and total spent per person.
        """
        self.tableNamesTotals.clearContents()
        for row, (key, values) in enumerate(self.nameDict.items()):
            name = QtWidgets.QTableWidgetItem(str(key))
            calc_total = str(sum(values))
            total = QtWidgets.QTableWidgetItem(f"${calc_total}")

            self.tableNamesTotals.setItem(row, 0, name)
            self.tableNamesTotals.setItem(row, 1, total)


    def remove_name(self) -> None:
        """
        Method to validate existence of name in nameDict and remove all instances of name
        with amounts from budget.csv, then reset relevant input fields.
        """
        name_search = self.inputRemove.text().strip().capitalize()

        if name_search not in self.nameDict:
            self.labelError.setText(f"Name not found")
            self.labelError.setVisible(True)
        else:
            self.nameDict.pop(name_search)
            self.inputDropName.clear()
            self.inputDropName.addItems(list(self.nameDict.keys()))

            with open("budget.csv", "w", newline="") as csvfile:
                budget = csv.writer(csvfile)
                budget.writerow(["Name", "Amount"])
                for name, amounts in self.nameDict.items():
                    for amount in amounts:
                        budget.writerow([name, amount])

            self.display_total()
            self.inputRemove.clear()
            self.labelError.setText(f"Recipient removed")
            self.labelError.setVisible(True)

