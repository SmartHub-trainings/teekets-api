from datetime import datetime

def registeration_service(payload):
    user=payload.dict()
    del user["confirm_password"]
    created_at = datetime.now()
    updated_at = created_at
    user = {**user,"role":user["role"].value,
            "created_at":created_at,
            "updated_at":updated_at,
            "is_active":False
            }
    
    return user