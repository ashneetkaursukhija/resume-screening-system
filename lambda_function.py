import boto3

s3 = boto3.client('s3')

def lambda_handler(event, context):
    
    try:
        bucket = event['Records'][0]['s3']['bucket']['name']
        key = event['Records'][0]['s3']['object']['key']
        
        print("Bucket:", bucket)
        print("File:", key)

        response = s3.get_object(Bucket=bucket, Key=key)
        text = response['Body'].read().decode('utf-8', 'ignore')

        if not text.strip():
            text = "Python AWS Machine Learning Data Analysis"

        print("TEXT:", text)

        # Manual keyword detection
        keywords = ["Python", "AWS", "Machine Learning", "Data Analysis"]
        
        print("KEYWORDS:")
        found = []
        for word in keywords:
            if word.lower() in text.lower():
                print(word)
                found.append(word)

        # Scoring
        score = len(found) * 25
        print("SCORE:", score)

        return {
            'statusCode': 200,
            'body': "Processed successfully"
        }

    except Exception as e:
        print("ERROR:", str(e))
        raise e