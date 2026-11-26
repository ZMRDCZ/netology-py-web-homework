"""REST API объявлений на aiohttp."""

import json
from datetime import datetime, timezone
from typing import Any

from aiohttp import web


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


ads: list[dict[str, Any]] = []
ad_id_counter = 0


def _next_ad_id() -> int:
    global ad_id_counter
    ad_id_counter += 1
    return ad_id_counter


def _find_ad(ad_id: int) -> dict[str, Any] | None:
    for ad in ads:
        if ad['id'] == ad_id:
            return ad
    return None


async def create_ad(request: web.Request) -> web.Response:
    try:
        body = await request.json()
    except json.JSONDecodeError:
        return web.json_response(
            {'error': 'invalid json'},
            status=400,
        )

    title = body.get('title')
    description = body.get('description')
    owner = body.get('owner')

    if not title or not description or not owner:
        return web.json_response(
            {
                'error': (
                    'fields title, description and owner are required'
                ),
            },
            status=400,
        )

    ad = {
        'id': _next_ad_id(),
        'title': title,
        'description': description,
        'owner': owner,
        'created_at': _utc_now_iso(),
    }
    ads.append(ad)
    return web.json_response(ad, status=201)


async def list_ads(request: web.Request) -> web.Response:
    return web.json_response(ads)


async def get_ad_by_path(request: web.Request) -> web.Response:
    ad_id = int(request.match_info['ad_id'])
    ad = _find_ad(ad_id)
    if ad is None:
        return web.json_response({'error': 'not found'}, status=404)
    return web.json_response(ad)


async def get_ad_by_query(request: web.Request) -> web.Response:
    raw_id = request.query.get('id')
    if raw_id is None:
        return await list_ads(request)

    try:
        ad_id = int(raw_id)
    except ValueError:
        return web.json_response(
            {'error': 'id must be an integer'},
            status=400,
        )

    ad = _find_ad(ad_id)
    if ad is None:
        return web.json_response({'error': 'not found'}, status=404)
    return web.json_response(ad)


async def update_ad(request: web.Request) -> web.Response:
    ad_id = int(request.match_info['ad_id'])
    ad = _find_ad(ad_id)
    if ad is None:
        return web.json_response({'error': 'not found'}, status=404)

    try:
        body = await request.json()
    except json.JSONDecodeError:
        return web.json_response(
            {'error': 'invalid json'},
            status=400,
        )

    for field in ('title', 'description', 'owner'):
        if field in body:
            ad[field] = body[field]

    return web.json_response(ad)


async def delete_ad(request: web.Request) -> web.Response:
    ad_id = int(request.match_info['ad_id'])
    ad = _find_ad(ad_id)
    if ad is None:
        return web.json_response({'error': 'not found'}, status=404)

    ads.remove(ad)
    return web.Response(status=204)


def create_app() -> web.Application:
    application = web.Application()
    application.add_routes(
        [
            web.post('/ads', create_ad),
            web.get('/ads', get_ad_by_query),
            web.get('/ads/{ad_id}', get_ad_by_path),
            web.put('/ads/{ad_id}', update_ad),
            web.delete('/ads/{ad_id}', delete_ad),
        ],
    )
    return application


def main() -> None:
    web.run_app(create_app(), host='0.0.0.0', port=8080)


if __name__ == '__main__':
    main()