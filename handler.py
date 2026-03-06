import boto3
import json
import os

sqs = boto3.client('sqs')
dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('FeedbacksReclamacoes')

def receber_feedback(event, context):
    """Lambda 1: Recebe do API Gateway e envia para SQS"""
    body = json.loads(event['body'])
    
    sqs.send_message(
        QueueUrl=os.environ['SQS_QUEUE_URL'],
        MessageBody=json.dumps(body)
    )
    
    return {
        "statusCode": 202,
        "body": json.dumps({"message": "Feedback recebido e em processamento!"})
    }

def processar_e_salvar(event, context):
    """Lambda 2: Disparada pelo SQS, salva no DynamoDB"""
    for record in event['Records']:
        dados = json.loads(record['body'])
        
        # Salvando no DynamoDB
        table.put_item(Item=dados)
        
        # Simulação de Notificação (Log)
        print(f"NOTIFICAÇÃO: Novo feedback de {dados['id_cliente']} registrado: {dados['categoria']}")
        
    return {"status": "sucesso"}