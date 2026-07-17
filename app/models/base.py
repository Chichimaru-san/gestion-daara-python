<<<<<<< HEAD
from datetime import datetime, timezone

from app import db
=======
from app import db
from datetime import datetime, timezone
>>>>>>> origin/Vyjin


class BaseModel(db.Model):

    __abstract__ = True

    cree_le = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    maj_le = db.Column(db.DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))

    def maj(self):
        self.maj_le = datetime.now(timezone.utc)



    def __repr__(self):
<<<<<<< HEAD
        return f"<{self.__class__.__name__}>"

    
=======
        return f"<{self.__class__.__name__} id={self.id}>"
>>>>>>> origin/Vyjin
