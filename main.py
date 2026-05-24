def convertFromFormat2 (jsonObject):

    # IMPLEMENT: Conversion From Type 2

    # convert ISO timestamp to milliseconds since epoch
    data = datetime.datetime.strptime(
        jsonObject['timestamp'],
        '%Y-%m-%dT%H:%M:%S.%fZ'
    )

    timestamp = round(
        (data - datetime.datetime(1970, 1, 1)).total_seconds() * 1000
    )

    locationParts = jsonObject['location'].split('/')

    # create the unified format
    result = {
        'deviceID': jsonObject['device']['id'],
        'deviceType': jsonObject['device']['type'],
        'timestamp': timestamp,
        'location': {
            'country': locationParts[0],
            'city': locationParts[1],
            'area': locationParts[2],
            'factory': locationParts[3],
            'section': locationParts[4]
        },
        'data': {
            'status': jsonObject['data']['status'],
            'temperature': jsonObject['data']['temperature']
        }
    }
    return result
