import csv
import json
from google.cloud import pubsub_v1      # pip install google-cloud-pubsub  ##to install
import glob                             # for searching for json file 
import os 

# Open the CSV file (replace 'your_file.csv' with your filename)
with open('Labels.csv', mode='r', newline='') as csv_file:
    csv_reader = csv.DictReader(csv_file)
    
    # Iterate over each row (which is a dictionary)
    for row in csv_reader:
        # Serialize the dictionary to a JSON string
        message = json.dumps(row)
        
        # Publish the message to Google Pub/Sub
        # Search the current directory for the JSON file (including the service account key) 
        # to set the GOOGLE_APPLICATION_CREDENTIALS environment variable.
        files=glob.glob("*.json")
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"]=files[0];

        # Set the project_id with your project ID
        project_id="potent-catwalk-452723-u1";
        topic_name = "testTopic";   # change it for your topic name if needed

        # create a publisher and get the topic path for the publisher
        publisher = pubsub_v1.PublisherClient()
        topic_path = publisher.topic_path(project_id, topic_name)
        print(f"Published messages with ordering keys to {topic_path}.")

        # convert the string to bytes (serialization)
        message=str(message).encode('utf-8')
        
        # send the value
        print("Producing a record: {}".format(message))    
        future = publisher.publish(topic_path, message);
        
        #ensure that the publishing has been completed successfully
        future.result()
        