#WeatherApp

import sys
import requests
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QLineEdit,QPushButton,QVBoxLayout
from PyQt5.QtCore import Qt


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label=QLabel("Enter city name:",self)
        self.city_input=QLineEdit(self)
        self.get_wather_button=QPushButton("Get Weather",self)
        self.temperature_label=QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label=QLabel(self)
        self.initUI()

    def initUI(self):
        vbox=QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.city_input)
        vbox.addWidget(self.get_wather_button)
        vbox.addWidget(self.temperature_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        self.setLayout(vbox)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.city_input.setAlignment(Qt.AlignCenter)
        self.temperature_label.setAlignment(Qt.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignCenter)
        self.description_label.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.city_input.setObjectName("city_input")
        self.get_wather_button.setObjectName("weather")
        self.temperature_label.setObjectName("temperature")
        self.emoji_label.setObjectName("emoji")
        self.description_label.setObjectName("description")

        self.setStyleSheet("""
                           
                           QLabel#city_label{
                           font-size:40px;
                           font-style:italic;
                           min-height:60px;

                           }

                           QLineEdit#city_input{
                           font-size:40px;
                           padding: 10px;

                           }

                           QPushButton#weather{
                           font-size:30px;
                           font-weight:bold;
                           }
                           
                           QLabel#temperature{
                           font-size:75px;
                           }

                           QLabel#emoji{
                           font-size:100px;
                           
                           }

                           QLabel#description{
                           font-size:50px;
                           }
                           
                           """)
        
        self.get_wather_button.clicked.connect(self.get_weather)
        
    def get_weather(self):
        api_key="5997b839b5050b8cc05b0f24652e12fe"
        city=self.city_input.text()
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city} &appid={api_key}"
        
        try:
            response=requests.get(url)
            response.raise_for_status()
            data=response.json()
            
            if data.get("cod")==200:
                self.display_weather(data)
        
        except requests.exceptions.HTTPError:
            match response.status_code:
                case 400:
                    self.display_err("Bad request \n Please check your input")
                case 401:
                    self.display_err("Unauthorized \n Invalid API Key")
                case 403:
                    self.display_err("Forbidden \n Access is denied")
                case 404:
                    self.display_err("Not found \n City not found")
                case 500:
                    self.display_err("Internal server error \n Please try again later")
                case 502:
                    self.display_err("Bad Gateway \n Invalid response from the server")
                case 503:
                    self.display_err("Service Unavailable \n Service is down")
                case 504:
                    self.display_err("Gateway Timeout \n No response from the server")
                case _:
                    self.display_err("HTTP error occured")
                
        except requests.exceptions.RequestException:
            pass

    
    def display_err(self,message):
        self.temperature_label.setText(message)
        self.temperature_label.setStyleSheet("font-size:30px;")

    def display_weather(self,data):
        temperature=data.get("main").get("temp")
        celsius = temperature - 273.15
        self.temperature_label.setText(f"{celsius:.0f}°C")
        weather_description=data["weather"][0]["description"]
        self.description_label.setText(weather_description)
        weather_id=data["weather"][0]["id"]
        self.emoji_label.setText(self.get_weather_emoji(weather_id))
        

    @staticmethod
    def get_weather_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "\u26C8"  

        
        elif 300 <= weather_id <= 321:
            return "\U0001F326"  

        
        elif 500 <= weather_id <= 531:
            return "\U0001F327"  

       
        elif 600 <= weather_id <= 622:
            return "\u2744"  

        
        elif 701 <= weather_id <= 781:
            return "\U0001F32B"  

        
        elif weather_id == 800:
            return "\u2600"  

        
        elif 801 <= weather_id <= 804:
            return "\u2601"  

        
        elif 900 <= weather_id <= 906:
            return "\U0001F32A"  

        
        elif 951 <= weather_id <= 962:
            return "\U0001F4A8"  

       
        else:
            return "\u2753"  


    
        

if __name__=="__main__":
    app=QApplication(sys.argv)
    weather_app=WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())

