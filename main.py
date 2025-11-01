from aiohttp import web
import json
from datetime import datetime
import uuid

# Хранилище объявлений в памяти
ads = {}


# Создать объявление (POST)

async def create_ad(request):
    try:
        data = await request.json()
        title = data.get("title")
        description = data.get("description")
        owner = data.get("owner")

        if not all([title, description, owner]):
            return web.json_response({"error": "Missing required fields"}, status=400)

        ad_id = str(uuid.uuid4())
        ad = {
            "id": ad_id,
            "title": title,
            "description": description,
            "owner": owner,
            "created_at": datetime.utcnow().isoformat()
        }
        ads[ad_id] = ad
        return web.json_response(ad, status=201)

    except json.JSONDecodeError:
        return web.json_response({"error": "Invalid JSON"}, status=400)



# Получить объявление (GET)

async def get_ad(request):
    ad_id = request.match_info.get("ad_id")
    ad = ads.get(ad_id)
    if not ad:
        return web.json_response({"error": "Ad not found"}, status=404)
    return web.json_response(ad)



# Удалить объявление (DELETE)

async def delete_ad(request):
    ad_id = request.match_info.get("ad_id")
    if ad_id not in ads:
        return web.json_response({"error": "Ad not found"}, status=404)
    del ads[ad_id]
    return web.json_response({"status": f"Ad {ad_id} deleted"})



# Настройка приложения

def setup_routes(app):
    app.router.add_post("/ads", create_ad)
    app.router.add_get("/ads/{ad_id}", get_ad)
    app.router.add_delete("/ads/{ad_id}", delete_ad)


app = web.Application()
setup_routes(app)

if __name__ == "__main__":
    web.run_app(app, host="127.0.0.1", port=8080)
