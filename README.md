# URL Shortener API

A simple URL shortener built with Flask and SQLite.

## Setup

```bash
pip install -r requirements.txt
python app.py
```

The server runs at `http://127.0.0.1:5000`.

---

## API Endpoints

### Shorten a URL
**POST** `/shorten`

```bash
curl -X POST http://localhost:5000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com/some/long/path"}'
```

Optional custom code:
```bash
curl -X POST http://localhost:5000/shorten \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.example.com", "code": "mylink"}'
```

**Response:**
```json
{
  "short_url": "http://localhost:5000/abc123",
  "code": "abc123",
  "original_url": "https://www.example.com/some/long/path"
}
```

---

### Redirect to original URL
**GET** `/<code>`

Visiting `http://localhost:5000/abc123` redirects to the original URL.

---

### Get link info
**GET** `/info/<code>`

```bash
curl http://localhost:5000/info/abc123
```

**Response:**
```json
{
  "code": "abc123",
  "original_url": "https://www.example.com/some/long/path",
  "created_at": "2024-01-15 10:30:00"
}
```

---

### List all links
**GET** `/urls`

```bash
curl http://localhost:5000/urls
```

---

### Delete a link
**DELETE** `/<code>`

```bash
curl -X DELETE http://localhost:5000/abc123
```



output:
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/8d7b9ad9-3a4e-46cd-aa4d-4be49fc75f53" />

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/ca718dcf-8bee-478c-b7ea-8d39d65f2727" />


