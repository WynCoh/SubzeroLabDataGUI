import py_thorlabs_tsp as thorlabs

#print out the number of decvices connected, and the error code if ther is one
def howManyDevices():
    deviceTuple = thorlabs._findRsrc()
    errorCode, numOfDevice = deviceTuple
    print("You have",numOfDevice,"devices connected")
    if errorCode:
        print("The error code is: " + str(errorCode))
    return deviceTuple

def getLastHumidity():
    #this
    humidityTuple = thorlabs._getHumidityData()
    errorCode, humidity = humidityTuple
    if errorCode:
        print("Encountered an error while getting the last humidity reading. Error code: " + str(errorCode))
    print("The last humidity reading was: " + str(humidity) + "%")


def main():
    print("Running device commands:")
    howManyDevices()

    print("\nGetting the last humidity reading:")
    getLastHumidity()
 
main()

