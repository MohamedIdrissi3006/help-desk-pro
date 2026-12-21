from sqlalchemy import create_engine, text

from app.core.config import settings


def test_database_conenction():
    engine = create_engine(settings.database_url)
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        assert result.scalar() == 1