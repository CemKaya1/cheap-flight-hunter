from time import sleep 
import pandas as pd
from selenium import webdriver
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import os
import email_sender as email_sender
import constants
import seaborn as sns
import pandas as pd

#Settings for the browser
options = Options()
PROXY = "103.49.202.252:80"
options.add_argument('--proxy-server=%s' % PROXY)
driver = webdriver.Chrome()
sns.set_style("darkgrid")
sleepTime = 10.5


def sendEmail(location_data,price_list_with_dates):
    subject =  "ISTANBUL" + " -> "  + location_data['city'].upper()
    body = str(price_list_with_dates) #Email's body
    if len(price_list_with_dates) > 0: #Sends email only if there is prices to send
        email_sender.sendEmail(subject,body) #Sends email to me
def sendEmailwCsv(csv):
    subject = 'Cheap Flight Tickets'
    body = "Cheap flight tickets to destinations of your choices on desired dates." #Email's body
    if len(price_list_with_dates) > 0: #Sends email only if there is prices to send
        email_sender.sendEmailwCsv(subject,body,csv) #Sends email to me
#Extracting the first two flights from the website.
def find_cheapest_flight(to_location_city, to_location,flightType, oneway_departure_date):
    flight_info = constants.generateFlightInfo(to_location_city, to_location, oneway_departure_date)
    url = constants.giveUrl(flight_info, flightType)
    driver.get(url)
    sleep(sleepTime)
    #Getting the first x flight ticketresults
    flight_rows = []
    for i in range(2):
        if flightType == "arrival" or flightType == "departure":
            id = 'flight-' + str(i)
            flight_row = driver.find_elements(By.ID, id)
        else:
            class_name = 'matrix_parent_' + str(i)
            flight_row = driver.find_elements(By.CLASS_NAME, class_name)
        flight_rows.append(flight_row)
    sleep(1.6)

    #Insepting the data from flight result rows then getting the data we want
    price_list = []
    #The web element of flight info's row
    for flight_row in flight_rows:
        for WebElement in flight_row:
            elementHTML = WebElement.get_attribute('outerHTML')
            elementSoup = BeautifulSoup(elementHTML, 'html.parser')
        
            #Price
            if flightType == "arrival" or flightType == "departure":
                temp_price = elementSoup.find("span", {'class' : 'money-int'})

            else:
                temp_price = elementSoup.find("div", {'class' : 'flight-summary-price'})
            price_list.append(temp_price.text)
    print(price_list)

    return [price_list, flight_info]
    
data = {  #Initializing a dataframe 
    "City" :[],
}
date_variants = constants.oneway_departure_date_variants  
for i in range(len(date_variants)): #Creating an empty dataframe
    data[date_variants[i]] = [] 

for location_data in constants.arrival_variant: #Iterating through all the desired destinations
    date_variants = constants.oneway_departure_date_variants  #The desired dates
    print(location_data['city'] + " "+ location_data["city_code"]) #The headline text
    data["City"].append(location_data['city'])
    price_list_with_dates = [] #Data holder for email

    for i in range(len(date_variants)): #Trying every date
        #Getting the price values of flights according to cities and dates
        return_list = find_cheapest_flight(location_data['city'],location_data["city_code"],"departure", date_variants[i]) # Returns the cheapest flight prices
        
        #Displayment of cheap flights that are under the limit we set
        if return_list is not None and len(return_list[0]) > 0 and float(return_list[0][0]) < 3.000 and return_list[0][0] is not None :
            print(return_list[0][0] + " ALERT!!")
            price_list_with_dates.append("date: " + date_variants[i] +" -> "+ "price: " + str(return_list[0]))
        

        #Data writing for csv file
        if return_list is not None and len(return_list[0]) > 0 and return_list[0][0] is not None : 
            data[date_variants[i]].append(format(float(return_list[0][0]), ".3f"))
        else:
            data[date_variants[i]].append("NaN")

        
    #sendEmail(location_data,price_list_with_dates) # ***** EMAIL STUFF *****


def createDataVisualization():
    # Convert to DataFrame
    df = pd.DataFrame(data)
    df.to_csv("flightticket_data.csv", index=False, float_format="%.3f")  # Save as CSV
    
    
createDataVisualization()
sendEmailwCsv("flightticket_data.csv") # ***** EMAIL STUFF *****

def searchReturnFlights():
    return 3




def optimizerAlogrithm():
    return 5

def compareWithSofiaFlight():
    return 3
