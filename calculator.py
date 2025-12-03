import json

def lambda_handler(event, context):
    # CORS headers for browser access
    headers = {
        'Content-Type': 'application/json',
        'Access-Control-Allow-Origin': '*'
    }
    
    # Handle preflight OPTIONS request
    if event['requestContext']['http']['method'] == 'OPTIONS':
        headers['Access-Control-Allow-Methods'] = 'POST, OPTIONS'
        headers['Access-Control-Allow-Headers'] = 'Content-Type'
        return {'statusCode': 200, 'headers': headers, 'body': ''}
    
    try:
        # Parse the request
        body = json.loads(event.get('body', '{}'))
        operation = body.get('operation')
        num1 = float(body.get('num1', 0))
        num2 = float(body.get('num2', 0))
        
        # Calculate result
        if operation == 'add':
            result = num1 + num2
        elif operation == 'subtract':
            result = num1 - num2
        elif operation == 'multiply':
            result = num1 * num2
        elif operation == 'divide':
            if num2 == 0:
                return {
                    'statusCode': 400,
                    'headers': headers,
                    'body': json.dumps({'error': 'Cannot divide by zero!'})
                }
            result = num1 / num2
        else:
            return {
                'statusCode': 400,
                'headers': headers,
                'body': json.dumps({
                    'error': 'Invalid operation. Use: add, subtract, multiply, or divide'
                })
            }
        
        # Return success response
        return {
            'statusCode': 200,
            'headers': headers,
            'body': json.dumps({
                'operation': operation,
                'num1': num1,
                'num2': num2,
                'result': result
            })
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps({'error': f'Something went wrong: {str(e)}'})
        }
