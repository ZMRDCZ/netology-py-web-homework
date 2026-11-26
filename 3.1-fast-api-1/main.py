"""Сервис объявлений купли/продажи на FastAPI."""

from datetime import datetime, timezone
from typing import Optional

from fastapi import FastAPI, HTTPException, Query, status

from schemas import (
    AdvertisementCreate,
    AdvertisementResponse,
    AdvertisementUpdate,
)

app = FastAPI(title='Advertisement service')

advertisements: dict[int, dict] = {}
advertisement_id_counter = 0


def _next_advertisement_id() -> int:
    global advertisement_id_counter
    advertisement_id_counter += 1
    return advertisement_id_counter


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _matches_filters(
    item: dict,
    title: Optional[str],
    description: Optional[str],
    author: Optional[str],
    min_price: Optional[float],
    max_price: Optional[float],
) -> bool:
    if title is not None and title.lower() not in item['title'].lower():
        return False
    if description is not None and (
        description.lower() not in item['description'].lower()
    ):
        return False
    if author is not None and author.lower() not in item['author'].lower():
        return False
    if min_price is not None and item['price'] < min_price:
        return False
    if max_price is not None and item['price'] > max_price:
        return False
    return True


@app.post(
    '/advertisement',
    response_model=AdvertisementResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_advertisement(
    payload: AdvertisementCreate,
) -> AdvertisementResponse:
    ad_id = _next_advertisement_id()
    item = {
        'id': ad_id,
        'title': payload.title,
        'description': payload.description,
        'price': payload.price,
        'author': payload.author,
        'created_at': _utc_now(),
    }
    advertisements[ad_id] = item
    return AdvertisementResponse(**item)


@app.get(
    '/advertisement/{advertisement_id}',
    response_model=AdvertisementResponse,
)
def get_advertisement(advertisement_id: int) -> AdvertisementResponse:
    item = advertisements.get(advertisement_id)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='advertisement not found',
        )
    return AdvertisementResponse(**item)


@app.get('/advertisement', response_model=list[AdvertisementResponse])
def search_advertisements(
    title: Optional[str] = Query(default=None),
    description: Optional[str] = Query(default=None),
    author: Optional[str] = Query(default=None),
    min_price: Optional[float] = Query(default=None, gt=0),
    max_price: Optional[float] = Query(default=None, gt=0),
) -> list[AdvertisementResponse]:
    result = []
    for item in advertisements.values():
        if _matches_filters(
            item,
            title,
            description,
            author,
            min_price,
            max_price,
        ):
            result.append(AdvertisementResponse(**item))
    return result


@app.patch(
    '/advertisement/{advertisement_id}',
    response_model=AdvertisementResponse,
)
def update_advertisement(
    advertisement_id: int,
    payload: AdvertisementUpdate,
) -> AdvertisementResponse:
    item = advertisements.get(advertisement_id)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='advertisement not found',
        )

    updates = payload.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='no fields to update',
        )

    item.update(updates)
    return AdvertisementResponse(**item)


@app.delete(
    '/advertisement/{advertisement_id}',
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_advertisement(advertisement_id: int) -> None:
    if advertisement_id not in advertisements:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='advertisement not found',
        )
    del advertisements[advertisement_id]