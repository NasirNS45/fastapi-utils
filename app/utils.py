import logging
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

logger = logging.getLogger(__name__)

def safe_db_commit(db: Session, obj):
    """
    Safely commit a SQLAlchemy object.
    Rolls back on error and logs the exception.
    """
    try:
        db.add(obj)
        db.commit()
        db.refresh(obj)
        return obj
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"DB commit failed: {e}")
        raise
