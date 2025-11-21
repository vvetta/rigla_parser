from typing import Optional, List, Any
from pydantic import BaseModel, Field


class PromoLabelExtItem(BaseModel):
    typename: str = Field(alias="__typename")

    nameplate_id: Optional[int] = None
    tooltip: Optional[str] = None
    image: Optional[str] = None
    loan_months: Optional[int] = None
    interest_rate: Optional[int] = None
    monthly_payment: Optional[int] = None
    isg_monthly_payment: Optional[Any] = None
    isg_type: Optional[Any] = None

    name: Optional[str] = None
    color: Optional[str] = None
    url: Optional[str] = None
    target_image_indexes: Optional[List[int]] = None
    product_attribute: Optional[Any] = None


class OrigPreparat(BaseModel):
    label: Optional[str] = None


class Thumbnail(BaseModel):
    url: Optional[str] = None
    label: Optional[str] = None


class PriceAmount(BaseModel):
    value: Optional[Any] = None


class PricePart(BaseModel):
    amount: Optional[PriceAmount] = None


class Price(BaseModel):
    oldPrice: Optional[PricePart] = None
    regularPrice: Optional[PricePart] = None


class ManufacturerID(BaseModel):
    label: Optional[str] = None


class Category(BaseModel):
    id: int
    name: str


class SearchItem(BaseModel):
    id: int
    sku: Optional[str] = None
    name: Optional[str] = None
    url_key: Optional[str] = None

    promo_label: List[Any] = []
    promo_label_ext: List[PromoLabelExtItem] = []

    is_isg: Optional[Any] = None
    price_isg: Optional[Any] = None
    max_qty_in_pvz: Optional[Any] = None

    is_x: Optional[int] = None
    orig_preparat: Optional[OrigPreparat] = None
    thumbnail: Optional[Thumbnail] = None
    price: Optional[Price] = None
    manufacturer_id: Optional[ManufacturerID] = None

    is_in_stock: Optional[str] = None
    is_big_money: Optional[str] = None
    delivery: Optional[str] = None
    delivery_status: Optional[int] = None

    termolabil_preparat: Optional[str] = None
    thermolabile: Optional[str] = None

    manufactures_url: Optional[str] = None
    brands_url: Optional[str] = None
    highlight: Optional[str] = None

    categories: List[Category] = []


class Rating(BaseModel):
    attribute_code: Optional[str]
    id: int
    review_id: int
    value: int


class Review(BaseModel):
    admin_answer: Optional[str]
    review_comments: List[dict]
    created_at: Optional[str]
    customer_id: Optional[int]
    detail: str
    entity_pk_value: Optional[int]
    id: int
    nickname: Optional[str]
    product: Optional[dict]
    ratings: List[Rating]
    review_entity: Optional[str]
    review_status: Optional[int]
    review_type: Optional[int]
    store_id: Optional[int]
    stores: List[int]
    title: Optional[str]
