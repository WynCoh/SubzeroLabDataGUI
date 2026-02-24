from logging import root
import time
from tkinter import ttk

import py_thorlabs_tsp as thorlabs
import tkinter as tk
#my container class to hold the devices and their data
from device_container import DeviceContainer

def loadGUI(deviceContainer):
    root = tk.Tk()
    root.title("Subzero Lab Data GUI")

    #set window hight
    windowWidth = 200
    deviceLen = deviceContainer.getLength()
    windowHight = windowWidth * deviceLen
    root.geometry(f"{windowWidth}x{windowHight}")

    #create input for update time
    updateLabel = tk.Label(root, text="Update Time (seconds):")
    updateLabel.grid(row=0, column=3, sticky="ew")
    updateEntry = tk.Entry(root)
    updateEntry.grid(row=0, column=4, sticky="ew")
    
    #create grid for data 
    #rows for each device
    root.rowconfigure(0, weight=1)
    for i in range(deviceLen):
        root.rowconfigure(i+1, weight=1)
    
    #configure columns(same # every time name, temp and humidity)
    root.columnconfigure(0, weight=2)
    root.columnconfigure(1, weight=2)
    root.columnconfigure(2, weight=2)

    #create column labels
    columnTempLabel = tk.Label(root, text="Temperature (°C)")
    columnTempLabel.grid(row=0, column=1, sticky="ew")
    columnNameLabel = tk.Label(root, text="Device Name")
    columnNameLabel.grid(row=0, column=0, sticky="ew")
    columnHumidityLabel = tk.Label(root, text="Humidity (%)")
    columnHumidityLabel.grid(row=0, column=2, sticky="ew")

    #create labels and store them in a list
    nameLabels = []
    tempLabels = []
    humidityLabels = []
    for i in range(deviceLen):
        nameLabel = tk.Label(root, text=deviceContainer.getNames()[i])
        nameLabel.grid(row=i+1, column=0, sticky="ew")
        nameLabels.append(nameLabel)

        tempLabel = tk.Label(root, text=str(deviceContainer.getTemp()[i]))
        tempLabel.grid(row=i+1, column=1, sticky="ew")
        tempLabels.append(tempLabel)

        humidityLabel = tk.Label(root, text=str(deviceContainer.getHumid()[i]))
        humidityLabel.grid(row=i+1, column=2, sticky="ew")
        humidityLabels.append(humidityLabel)
    
    def updateLabels():
        x = updateEntry.get()
        if not x.isdigit():
            x = 1 #default update time is 1 second if the input is not a valid number
        
        #update length in case devices are added or removed
        deviceLen = deviceContainer.getLength()

        #update labels
        for i in range(deviceLen):
            nameLabels[i].config(text=deviceContainer.getNames()[i])
            tempLabels[i].config(text=str(deviceContainer.getTemp()[i])+"°C")
            humidityLabels[i].config(text=str(deviceContainer.getHumid()[i])+"%")
        root.after(1000*x, updateLabels) #update every x seconds

    root.after(1000, updateLabels)
    root.mainloop()


def main():
    print("running on startup...hello")
    #creating the device contianer
    deviceContainer = DeviceContainer()

    #printing info from device container
    print("Printing device info: ")
    deviceContainer.displayDeviceData()

    #load windows
    print("loading windows...")
    loadGUI(deviceContainer)
    
        



main()