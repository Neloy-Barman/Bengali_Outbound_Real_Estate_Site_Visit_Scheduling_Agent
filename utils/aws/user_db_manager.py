import boto3
import logging
from dataclasses import asdict
from configs.aws_cf import (
    POP_KEYS,
    TABLE_NAME,
    AWS_REGION,
    AWS_ACCESS_KEY_ID,
    AWS_SECRET_ACCESS_KEY
) 
from utils.classes.usersession import UserSessionInfo
from botocore.exceptions import NoCredentialsError

class UserDBManager:
    def __init__(self, table_name: str = TABLE_NAME):
        self.client = boto3.resource(
            "dynamodb",
            region_name=AWS_REGION,
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY
        )
        self.table = self.client.Table(table_name)

    def update_item(self, session_data: UserSessionInfo = {}):
        # Conversting Class to Dict
        session_dict = asdict(session_data)
        # Key Extraction
        key = {'mobile_number': session_dict.pop('mobile_number')}
        # Removing unnecessary columns
        session_dict = {k: v for k, v in session_dict.items() if k not in POP_KEYS}
        # Build update expression
        update_expression = "SET "
        expression_attribute_values = {}
        expression_attribute_names = {}
        for idx, (k, v) in enumerate(session_dict.items()):
            update_expression += f"#{k} = :{k}, "
            expression_attribute_names[f"#{k}"] = k
            expression_attribute_values[f":{k}"] = v
        
        # Remove trailing comma and space
        update_expression = update_expression.rstrip(', ')
    
        try:
            # Perform update operation
            response = self.table.update_item(
                Key=key,
                UpdateExpression=update_expression,
                ExpressionAttributeNames=expression_attribute_names,
                ExpressionAttributeValues=expression_attribute_values,
                ReturnValues="UPDATED_NEW"
            )

            return response
        except NoCredentialsError as e:
            logging.info(f"Credentials Error in data updation: {e}")
            return None