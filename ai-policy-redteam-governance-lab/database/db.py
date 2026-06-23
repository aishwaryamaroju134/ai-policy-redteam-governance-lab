from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from config.settings import DATABASE_URL

def get_engine():
    return create_engine(DATABASE_URL, pool_pre_ping=True)

def save_review(severity: str, risk_score: int, categories: str, final_report: str):
    engine = get_engine()
    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    '''
                    INSERT INTO governance_reviews (severity, risk_score, categories, final_report)
                    VALUES (:severity, :risk_score, :categories, :final_report)
                    '''
                ),
                {
                    "severity": severity,
                    "risk_score": risk_score,
                    "categories": categories,
                    "final_report": final_report,
                },
            )
    except SQLAlchemyError:
        return False

    return True
