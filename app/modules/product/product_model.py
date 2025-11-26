from mongoengine import Document, StringField, FloatField, IntField, ReferenceField, BooleanField, DateTimeField
from app.modules.user.user_model import User
import datetime

class Product(Document):
    name = StringField(required=True, max_length=200)
    description = StringField()
    price = FloatField(required=True, min_value=0)
    quantity = IntField(default=0, min_value=0)
    category = StringField()
    user_id = ReferenceField(User, required=True)
    is_deleted = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.datetime.utcnow)
    updated_at = DateTimeField(default=datetime.datetime.utcnow)

    meta = {"collection": "products"}

    def save(self, *args, **kwargs):
        self.updated_at = datetime.datetime.utcnow()
        return super().save(*args, **kwargs)