import xml.etree.ElementTree as ET #reads the apple health xml file
import pandas as pd

xml_file = "export/apple_health_export/export.xml"

#dictionary eith what measurements I want key is names apple has value is name you give them
wanted_types = {
    "HKQuantityTypeIdentifierHeartRate": "heart_rate",
    "HKQuantityTypeIdentifierRestingHeartRate": "resting_heart_rate",
    "HKQuantityTypeIdentifierHeartRateVariabilitySDNN": "hrv",
    "HKQuantityTypeIdentifierRespiratoryRate": "respiratory_rate",
    "HKQuantityTypeIdentifierStepCount": "steps",
    "HKQuantityTypeIdentifierAppleSleepingWristTemperature": "wrist_temperature",
    "HKCategoryTypeIdentifierSleepAnalysis": "sleep"
}

#creates empty listy where each health typr will be stored
data = {
    "heart_rate": [],
    "resting_heart_rate": [],
    "hrv": [],
    "respiratory_rate": [],
    "steps": [],
    "wrist_temperature": [],
    "sleep": []
}

#reads through the xml file 
for event, elem in ET.iterparse(xml_file, events=("end",)):

    #checks if its a health measurement
    if elem.tag == "Record":

        #what health measurment is it
        record_type = elem.attrib.get("type")

        #if measuremnt is in what we want then store it
        if record_type in wanted_types:

            category = wanted_types[record_type]

            data[category].append({
                "source": elem.attrib.get("sourceName"),
                "unit": elem.attrib.get("unit"),
                "value": elem.attrib.get("value"),
                "start_date": elem.attrib.get("startDate"),
                "end_date": elem.attrib.get("endDate"),
                "creation_date": elem.attrib.get("creationDate")
            })

        elem.clear()


for name, records in data.items():

    df = pd.DataFrame(records)

    df.to_csv(f"{name}.csv", index=False)

    print(name, len(df))