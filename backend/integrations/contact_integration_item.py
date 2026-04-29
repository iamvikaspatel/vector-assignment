from datetime import datetime
from typing import Optional

class ContactIntegrationItem:
    def __init__(
        self,
        id: Optional[str] = None,
        createdAt: Optional[datetime] = None,
        updatedAt: Optional[datetime] = None,
        firstName: Optional[str] = None,
        lastName: Optional[str] = None,
        email: Optional[str] = None,
        archived: Optional[bool] = False,
    ):
        self.id = id
        self.createdAt = createdAt
        self.updatedAt = updatedAt
        self.firstName = firstName
        self.lastName = lastName
        self.email = email
        self.archived = archived
