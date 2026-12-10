"""Selfie thumbnails live only until HR/Admin decides, and never enter backups."""
import io

from PIL import Image
from sqlalchemy import create_engine, text

from app import backups, database
from app.services import review_thumbnail


def _db(monkeypatch, tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'review.db'}")
    monkeypatch.setattr(database, 'engine', engine)
    monkeypatch.setattr(database, '_active_url', 'sqlite:///review.db')
    monkeypatch.setattr(database, '_startup_error', '')
    database.init_db()
    with engine.begin() as c:
        c.execute(text("INSERT INTO employees(id,staff_id,name) VALUES(1,'R1','Employee')"))
        c.execute(text("""INSERT INTO attendance_fingerprints(employee_id,action,phash,ahash,dhash,embedding,
            image_data,decision,review_status,latitude,longitude)
            VALUES(1,'check_in','p','a','d','[1,2]','PHOTO','accept','pending',25,89)"""))
    return engine


def test_backup_never_contains_selfie_thumbnails(monkeypatch, tmp_path):
    _db(monkeypatch, tmp_path)
    monkeypatch.setenv("BACKUP_DIR", str(tmp_path / "b"))
    path = backups.create_full_backup(tmp_path / "b" / "x.buraq")
    payload = backups.read_backup(path)
    rows = payload["tables"]["attendance_fingerprints"]
    assert len(rows) == 1
    assert rows[0]["image_data"] is None
    assert rows[0]["embedding"] == "[1,2]"  # the face data itself is still backed up


def test_review_thumbnail_is_small():
    buf = io.BytesIO()
    Image.new("RGB", (1600, 2000), (120, 90, 60)).save(buf, format="JPEG")
    thumb = review_thumbnail(buf.getvalue())
    import base64
    with Image.open(io.BytesIO(base64.b64decode(thumb))) as img:
        assert max(img.size) <= 450
