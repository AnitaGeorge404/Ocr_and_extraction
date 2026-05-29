from io import BytesIO

from PIL import Image


def _make_image_bytes() -> bytes:
    image = Image.new("RGB", (300, 120), color="white")
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    return buffer.getvalue()


def test_process_documents(client) -> None:
    response = client.post(
        "/api/documents/process",
        files={"files": ("sample.png", _make_image_bytes(), "image/png")},
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "processing"
    assert len(payload["document_ids"]) == 1


def test_list_documents(client) -> None:
    client.post("/api/documents/process", files={"files": ("sample.png", _make_image_bytes(), "image/png")})
    response = client.get("/api/documents")

    assert response.status_code == 200
    payload = response.json()
    assert len(payload["items"]) == 1


def test_get_document_result(client) -> None:
    process_response = client.post(
        "/api/documents/process",
        files={"files": ("sample.png", _make_image_bytes(), "image/png")},
    )
    document_id = process_response.json()["document_ids"][0]

    response = client.get(f"/api/documents/{document_id}/result")

    assert response.status_code == 200
    payload = response.json()
    assert payload["id"] == document_id
    assert "confidence" in payload

