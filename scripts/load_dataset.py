import pandas as pd
from sqlalchemy.orm import Session

from app.db.database import SessionLocal
from app.models.reviews import Review


CSV_PATH = "amazon_dataset.csv"  
BATCH_SIZE = 500


def load_dataset():
    db: Session = SessionLocal()

    try:
        print("📥 Reading CSV file...")                                                                                       
        df = pd.read_csv(CSV_PATH)

        print("📊 Columns found:", df.columns.tolist())

        required_columns = {"title", "text", "rating", "target"}
        missing = required_columns - set(df.columns)

        if missing:
            raise ValueError(f"Missing required columns: {missing}")

        records = []
        total_inserted = 0

        for idx, row in df.iterrows():
            review = Review(
                title=str(row["title"]),
                review_text=str(row["text"]),
                rating=float(row["rating"]) if not pd.isna(row["rating"]) else None,
                target=int(row["target"]),
            )
            records.append(review)

            if len(records) >= BATCH_SIZE:
                db.bulk_save_objects(records)
                db.commit()
                total_inserted += len(records)
                print(f"✅ Inserted {total_inserted} records")
                records.clear()

        # Insert remaining records
        if records:
            db.bulk_save_objects(records)
            db.commit()
            total_inserted += len(records)

        print(f"🎉 Dataset loading completed. Total records: {total_inserted}")

    except Exception as e:
        db.rollback()
        print("❌ Error:", e)

    finally:
        db.close()


if __name__ == "__main__":
    load_dataset()


# import pandas as pd
# df = pd.read_csv("amazon_dataset.csv")
# print(df.columns)
