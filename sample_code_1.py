import json

def lambda_handler(event, context):
    # Get the HTTP method (GET, POST, etc.)
    method = event['requestContext']['http']['method']
    
    # Get the request body if it exists
    body = {}
    if event.get('body'):
        body = json.loads(event['body'])
    
    # Create a response
    response_data = {
        'message': 'Success! Your Lambda Function URL is working!',
        'method': method,
        'data_received': body,
        'tip': 'Try sending JSON data in the body!'
    }
    
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'  # Allow browser access
        },
        'body': json.dumps(response_data)
    }
