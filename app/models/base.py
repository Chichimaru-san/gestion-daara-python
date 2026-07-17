from app import db
from datetime import datetime, timezone


class BaseModel(db.Model):

    __abstract__ = True

    cree_le = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    maj_le = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    def maj(self):
        self.maj_le = datetime.now(timezone.utc)

    def __repr__(self):
        return f"<{self.__class__.__name__}>"