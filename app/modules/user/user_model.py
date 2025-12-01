from mongoengine import Document, StringField, EmailField, BooleanField, DateTimeField, ObjectIdField
import datetime

class User(Document):
    email = EmailField(required=True, unique=True)
    username = StringField()
    first_name = StringField()
    last_name = StringField()
    password = StringField(required=True)
    user_type = StringField(default="user")
    company_id = ObjectIdField()  # Links user to company (for COMPANY_OWNER and USER roles)
    is_deleted = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.datetime.utcnow)

    meta = {"collection": "users"}
