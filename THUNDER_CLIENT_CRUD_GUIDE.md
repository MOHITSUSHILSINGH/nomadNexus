# Thunder Client CRUD Operations Guide for NomadNexus

## API Endpoints

Base URL: `http://127.0.0.1:8000`

### Endpoints:
1. **GET/POST** `/api/destinations/` - List all or create destination
2. **GET/PUT/DELETE** `/api/destinations/<id>/` - Get, update, or delete specific destination

---

## Setup Instructions

### 1. Start Django Server
```bash
python manage.py runserver
```

### 2. Open Thunder Client in VS Code
- Install Thunder Client extension if not installed
- Click Thunder Client icon in VS Code sidebar
- Create a new collection: "NomadNexus API"

---

## CRUD Operations with Sample Data

### 1. CREATE (POST) - Add New Destination

**Request:**
- **Method:** `POST`
- **URL:** `http://127.0.0.1:8000/api/destinations/`
- **Headers:**
  ```
  Content-Type: application/json
  ```
- **Body (JSON):**
```json
{
  "name": "Goa",
  "desc": "Beautiful beaches, vibrant nightlife, and Portuguese heritage. Perfect for beach lovers and party enthusiasts.",
  "price": 25000,
  "offer": true
}
```

**Sample Data for Multiple Destinations:**

**Destination 1:**
```json
{
  "name": "Goa",
  "desc": "Beautiful beaches, vibrant nightlife, and Portuguese heritage. Perfect for beach lovers and party enthusiasts.",
  "price": 25000,
  "offer": true
}
```

**Destination 2:**
```json
{
  "name": "Kerala",
  "desc": "Serene backwaters, lush greenery, and houseboat experiences. Known as God's Own Country.",
  "price": 30000,
  "offer": false
}
```

**Destination 3:**
```json
{
  "name": "Rajasthan",
  "desc": "Majestic palaces, forts, desert safaris, and rich culture. Experience royal India.",
  "price": 35000,
  "offer": true
}
```

**Destination 4:**
```json
{
  "name": "Himachal Pradesh",
  "desc": "Snow-capped mountains, hill stations, and adventure sports. Perfect for nature lovers.",
  "price": 28000,
  "offer": false
}
```

**Destination 5:**
```json
{
  "name": "Kashmir",
  "desc": "Paradise on Earth with Dal Lake, beautiful gardens, and snow-covered mountains.",
  "price": 40000,
  "offer": true
}
```

**Destination 6:**
```json
{
  "name": "Tamil Nadu",
  "desc": "Ancient temples, beautiful beaches, and rich Dravidian culture.",
  "price": 22000,
  "offer": false
}
```

**Expected Response:**
```json
{
  "id": 1,
  "name": "Goa",
  "desc": "Beautiful beaches, vibrant nightlife, and Portuguese heritage. Perfect for beach lovers and party enthusiasts.",
  "price": 25000,
  "offer": true,
  "message": "Destination created successfully"
}
```

---

### 2. READ (GET) - Get All Destinations

**Request:**
- **Method:** `GET`
- **URL:** `http://127.0.0.1:8000/api/destinations/`
- **Headers:** (None required)

**Expected Response:**
```json
[
  {
    "id": 1,
    "name": "Goa",
    "desc": "Beautiful beaches, vibrant nightlife, and Portuguese heritage.",
    "price": 25000,
    "offer": true,
    "img": "/media/pics/destination_1.jpg"
  },
  {
    "id": 2,
    "name": "Kerala",
    "desc": "Serene backwaters, lush greenery, and houseboat experiences.",
    "price": 30000,
    "offer": false,
    "img": null
  }
]
```

---

### 3. READ (GET) - Get Single Destination

**Request:**
- **Method:** `GET`
- **URL:** `http://127.0.0.1:8000/api/destinations/1/`
  (Replace `1` with the destination ID you want to retrieve)

**Expected Response:**
```json
{
  "id": 1,
  "name": "Goa",
  "desc": "Beautiful beaches, vibrant nightlife, and Portuguese heritage.",
  "price": 25000,
  "offer": true,
  "img": "/media/pics/destination_1.jpg"
}
```

**Error Response (if not found):**
```json
{
  "error": "Destination not found"
}
```

---

### 4. UPDATE (PUT) - Update Destination

**Request:**
- **Method:** `PUT`
- **URL:** `http://127.0.0.1:8000/api/destinations/1/`
  (Replace `1` with the destination ID you want to update)
- **Headers:**
  ```
  Content-Type: application/json
  ```
- **Body (JSON):**
```json
{
  "name": "Goa - Updated",
  "desc": "Updated description: Beautiful beaches, vibrant nightlife, and Portuguese heritage. Perfect for beach lovers.",
  "price": 28000,
  "offer": false
}
```

**Note:** You can update only specific fields. Omitted fields will remain unchanged.

**Partial Update Example:**
```json
{
  "price": 30000,
  "offer": true
}
```

**Expected Response:**
```json
{
  "id": 1,
  "name": "Goa - Updated",
  "desc": "Updated description: Beautiful beaches, vibrant nightlife, and Portuguese heritage.",
  "price": 28000,
  "offer": false,
  "message": "Destination updated successfully"
}
```

---

### 5. DELETE - Delete Destination

**Request:**
- **Method:** `DELETE`
- **URL:** `http://127.0.0.1:8000/api/destinations/1/`
  (Replace `1` with the destination ID you want to delete)
- **Headers:** (None required)

**Expected Response:**
```json
{
  "message": "Destination deleted successfully"
}
```

**Error Response (if not found):**
```json
{
  "error": "Destination not found"
}
```

---

## Complete Thunder Client Collection Setup

### Step 1: Create Collection
1. Open Thunder Client in VS Code
2. Click "New Collection"
3. Name it: "NomadNexus API"

### Step 2: Add Requests

#### Request 1: GET All Destinations
- **Name:** Get All Destinations
- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/destinations/`

#### Request 2: GET Single Destination
- **Name:** Get Destination by ID
- **Method:** GET
- **URL:** `http://127.0.0.1:8000/api/destinations/1/`
- **Note:** Change ID in URL as needed

#### Request 3: CREATE Destination
- **Name:** Create New Destination
- **Method:** POST
- **URL:** `http://127.0.0.1:8000/api/destinations/`
- **Headers:**
  - `Content-Type: application/json`
- **Body:** (Use sample JSON from above)

#### Request 4: UPDATE Destination
- **Name:** Update Destination
- **Method:** PUT
- **URL:** `http://127.0.0.1:8000/api/destinations/1/`
- **Headers:**
  - `Content-Type: application/json`
- **Body:** (Use sample JSON from above)

#### Request 5: DELETE Destination
- **Name:** Delete Destination
- **Method:** DELETE
- **URL:** `http://127.0.0.1:8000/api/destinations/1/`

---

## Testing Workflow

### Complete CRUD Test Sequence:

1. **CREATE** - Add 3-4 destinations using POST
2. **READ ALL** - Get all destinations using GET
3. **READ ONE** - Get specific destination by ID
4. **UPDATE** - Modify a destination using PUT
5. **READ ONE** - Verify update worked
6. **DELETE** - Remove a destination
7. **READ ALL** - Verify deletion

---

## Sample Test Data (Copy-Paste Ready)

### Test Data Set 1:
```json
{
  "name": "Goa",
  "desc": "Beautiful beaches, vibrant nightlife, and Portuguese heritage.",
  "price": 25000,
  "offer": true
}
```

### Test Data Set 2:
```json
{
  "name": "Kerala",
  "desc": "Serene backwaters, lush greenery, and houseboat experiences.",
  "price": 30000,
  "offer": false
}
```

### Test Data Set 3:
```json
{
  "name": "Rajasthan",
  "desc": "Majestic palaces, forts, desert safaris, and rich culture.",
  "price": 35000,
  "offer": true
}
```

### Test Data Set 4:
```json
{
  "name": "Himachal Pradesh",
  "desc": "Snow-capped mountains, hill stations, and adventure sports.",
  "price": 28000,
  "offer": false
}
```

### Test Data Set 5:
```json
{
  "name": "Kashmir",
  "desc": "Paradise on Earth with Dal Lake, beautiful gardens, and snow-covered mountains.",
  "price": 40000,
  "offer": true
}
```

---

## Common Status Codes

- **200 OK** - Successful GET, PUT, DELETE
- **201 Created** - Successful POST (creation)
- **400 Bad Request** - Invalid data in request
- **404 Not Found** - Destination ID doesn't exist
- **500 Internal Server Error** - Server error

---

## Troubleshooting

### Issue 1: "CSRF verification failed"
**Solution:** The `@csrf_exempt` decorator is already added, so this shouldn't happen. If it does, check that the decorator is present in views.py

### Issue 2: "Destination not found"
**Solution:** Check that the destination ID exists. Use GET all destinations first to see available IDs.

### Issue 3: "Invalid JSON"
**Solution:** Ensure Content-Type header is set to `application/json` and body is valid JSON.

### Issue 4: "Connection refused"
**Solution:** Make sure Django server is running (`python manage.py runserver`)

---

## Quick Reference Table

| Operation | Method | URL | Body Required |
|-----------|--------|-----|---------------|
| List All | GET | `/api/destinations/` | No |
| Get One | GET | `/api/destinations/<id>/` | No |
| Create | POST | `/api/destinations/` | Yes (JSON) |
| Update | PUT | `/api/destinations/<id>/` | Yes (JSON) |
| Delete | DELETE | `/api/destinations/<id>/` | No |

---

## Example: Complete CRUD Test in Thunder Client

### Step 1: Create Destination
```
POST http://127.0.0.1:8000/api/destinations/
Body: {"name": "Goa", "desc": "Beautiful beaches", "price": 25000, "offer": true}
Response: {"id": 1, "name": "Goa", ...}
```

### Step 2: Read All
```
GET http://127.0.0.1:8000/api/destinations/
Response: [{"id": 1, "name": "Goa", ...}]
```

### Step 3: Read One
```
GET http://127.0.0.1:8000/api/destinations/1/
Response: {"id": 1, "name": "Goa", ...}
```

### Step 4: Update
```
PUT http://127.0.0.1:8000/api/destinations/1/
Body: {"price": 28000, "offer": false}
Response: {"id": 1, "price": 28000, "offer": false, ...}
```

### Step 5: Delete
```
DELETE http://127.0.0.1:8000/api/destinations/1/
Response: {"message": "Destination deleted successfully"}
```

---

**Happy Testing! 🚀**

