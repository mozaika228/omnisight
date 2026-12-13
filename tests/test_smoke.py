from apps.api.config import settings


def test_qdrant_collection_configured():
    assert settings.QDRANT_COLLECTION == "video_frames"
