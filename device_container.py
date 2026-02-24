import py_thorlabs_tsp as thorlabs

class DeviceContainer:
    def __init__(self):
        self.devicelist = []
        # Tuple structure: (error code, number of devices connected)
        devicesTuple = thorlabs._findRsrc()
        detected_count = 0
        if isinstance(devicesTuple, (tuple, list)) and len(devicesTuple) >= 2:
            try:
                detected_count = int(devicesTuple[1])
            except Exception:
                detected_count = 0

        print("You have", detected_count, "devices connected")

        for i in range(detected_count):
            currentDevice = thorlabs.ThorlabsTsp01B()
            self.devicelist.append(currentDevice)

        # update stored length (constructor must not return a value)
        self.length = len(self.devicelist)
        print(self.devicelist)
        return None

    def displayDeviceData(self):
        if (len(self.devicelist) > 0):
            for device in self.devicelist:
                print("Device Serial Number: " + device._serial_no) #print out the serial number of the device, which is stored in the _serial_no attribute of the device object
                print("Device Shortend Serial Number: ",device._serial_no[-3:])
                print("Temperature: " + str(device.measure_temperature()) + "°C")
                print("Humidity: " + str(device.measure_humidity()) + "%")
        else:
            print("Unable to display device data as no devices were found.")
    def getTemp(self):
        temps = []
        for i in range(len(self.devicelist)):
            temp = self.devicelist[i].measure_temperature()
            temps.append(round(float(temp), 3))#round the temperature to 2 decimal places for better display
        return temps
    def getHumid(self):
        humids = []
        for i in range(len(self.devicelist)):
            humid = self.devicelist[i].measure_humidity()
            humids.append(round(float(humid), 3))#round the humidity to 2 decimal places for better display
        return humids
    def getLength(self):
        return self.length
    def getNames(self):
        names = []
        for i in range(len(self.devicelist)):
            name = self.devicelist[i]._serial_no
            names.append(name)
        return names
