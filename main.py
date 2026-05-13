import requests
import sys
from PyQt5.QtWidgets import (QApplication,QWidget,QLabel,QLineEdit,QComboBox,QPushButton,QVBoxLayout)
from PyQt5.QtCore import Qt
from dotenv import load_dotenv
import os
load_dotenv()

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.main_label=QLabel("Currency Convertor",self)
        self.from_combobox=QComboBox(self)
        self.to_combobox=QComboBox(self)
        self.currency_input=QLineEdit(self)
        self.convert_button=QPushButton("Convert",self)
        self.converted_label=QLabel(self)
        self.currencies=[ "USD","INR","EUR","JPY"]
        self.from_combobox.addItems(self.currencies)
        self.to_combobox.addItems(self.currencies)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Currency Convertor app")
        vbox=QVBoxLayout()
        vbox.addWidget(self.main_label)
        vbox.addWidget(self.from_combobox)
        vbox.addWidget(self.to_combobox)
        vbox.addWidget(self.currency_input)
        vbox.addWidget(self.convert_button)
        vbox.addWidget(self.converted_label)        
        self.setLayout(vbox)
        self.main_label.setObjectName("main_label")
        self.from_combobox.setObjectName("from_combobox")
        self.to_combobox.setObjectName("to_combobox")
        self.currency_input.setObjectName("currency_input")
        self.convert_button.setObjectName("convert_button")
        self.converted_label.setObjectName("converted_label")
        self.main_label.setAlignment(Qt.AlignCenter)
        self.currency_input.setAlignment(Qt.AlignCenter)
        self.converted_label.setAlignment(Qt.AlignCenter)
        self.setStyleSheet("""
        QWidget{
        background-color:#1e1e2f;
        }
        QLabel#main_label{
        font-size:42px;
        font-weight:bold;
        color:white;
        padding:20px;
        }
        QComboBox#from_combobox,
        QComboBox#to_combobox{
        font-size:28px;
        padding:12px;
        border:2px solid #4CAF50;
        border-radius:12px;
        background-color:white;
        color:black;
        margin:10px 40px;
        }
        QComboBox::drop-down{
        border:none;
        }
        QLineEdit#currency_input{
        font-size:30px;
        padding:12px;
        border:2px solid #2196F3;
        border-radius:12px;
        background-color:white;
        color:black;
        margin:10px 40px;
        }
        QPushButton#convert_button{
        font-size:30px;
        font-weight:bold;
        padding:12px;
        border:none;
        border-radius:15px;
        background-color:#4CAF50;
        color:white;
        margin:15px 80px;
        }
        QPushButton#convert_button:hover{
        background-color:#45a049;
        }
        QPushButton#convert_button:pressed{
        background-color:#3d8b40;
        }
        QLabel#converted_label{
        font-size:45px;
        font-weight:bold;
        color:#00e5ff;
        padding:25px;
        }
        """)
        self.convert_button.clicked.connect(self.convert_currency)
    def convert_currency(self):
        api_key=os.getenv("API_KEY")
        from_currency=self.from_combobox.currentText()
        to_currency=self.to_combobox.currentText()
        amount=self.currency_input.text()
        url=f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_currency}/{to_currency}"
        try:
            response=requests.get(url,timeout=5)
            response.raise_for_status()
            data=response.json()
            self.print_result(data)
        except requests.exceptions.HTTPError:
            match response.status_code:
                case 400:
                    self.print_error("Bad request")
                case 401:
                    self.print_error("Invalid API key")
                case 403:
                    self.print_error("Access forbidden")
                case 404:
                    self.print_error("Page not found")
                case 500:
                    self.print_error("Server Error")
                case _:
                    self.print_error("HTTP error")
        except ValueError:
            self.print_error("Enter the valid amount")
        except requests.exceptions.ConnectionError:
            self.print_error("No internet connection")
        except requests.exceptions.Timeout:
            self.print_error("Request timed out")
        except requests.exceptions.RequestException:
            self.print_error("Request error")

    def print_error(self,message):
        self.converted_label.setText(message)

    def print_result(self,data):
        rate=data["conversion_rate"]
        converted_amount=float(self.currency_input.text())*rate
        self.converted_label.setText(f"{self.currency_input.text()} {self.from_combobox.currentText()} = {converted_amount:.2f} {self.to_combobox.currentText()}")
def main():
    app=QApplication(sys.argv)
    window=Window()
    window.show()
    sys.exit(app.exec_())

if __name__=="__main__":
    main()