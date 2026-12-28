# required imports

from database.base import Base
from database.database import engine

import models


def init_database():
    Base.metadata.create_all(bind=engine)