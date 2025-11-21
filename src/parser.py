import requests
from random_user_agent import RandomUserAgent
from typing import List
from urllib.parse import quote

from models import SearchItem, Review

search_item_quary = """
query getProductBySearchPhrase($query: String, $pageSize: Int!, $currentPage: Int!){
    products: productsElastic(
        search: $query,
        pageSize: $pageSize,
        sort: {
            is_in_stock: DESC,
            is_x: ASC,
            score: DESC,
            presentation: DESC,
            region_product_qty: DESC,
            name: ASC, category_priority:DESC,
            search_weight: DESC,
            product_qty: DESC
        },
        currentPage: $currentPage,
        applyFilter: {}
    ) {
        searched_phrases
        total_count
        page_info {
            page_size
            current_page
        }
        items {
            id
            sku
            name
            url_key
            is_in_stock
            price {
                regularPrice {
                    amount { value }
                }
            }
        }
    }
}
"""

BASE_URL="https://www.rigla.ru/graphql"

def get_items_from_search_page(product_name: str) -> List[SearchItem]:
    r_ua = RandomUserAgent()
    ua_str = r_ua.get_random_desktop_agent()

    encoded_product_name = quote(product_name, safe="")

    headers: dict = {
        "User-Agent": ua_str,
        "Origin": "https://www.rigla.ru",
        "Referer": f'https://www.rigla.ru/search?q={encoded_product_name}',
        "Host": "www.rigla.ru",
    }

    result: List[SearchItem] = []

    try_count: int = 5
    current_page: int = 1
    while True:
        payload = {"query": search_item_quary,
            "variables": {"query": product_name,"pageSize": 20,
                "currentPage": current_page}}

        try:
            response = requests.post(BASE_URL, headers=headers, json=payload)
            response.raise_for_status()
            json_data = response.json()
            
            if not json_data.get("data"):
                raise RuntimeError("Пришел не валидный json!", json_data)

            items = json_data["data"]["products"]["items"]

            if len(items) >= json_data["data"]["products"]["page_info"]["page_size"]:
                current_page += 1

            if len(items) == 0:
                break

            valid_items = [SearchItem.model_validate(item) for item in items]
            result.extend(valid_items)

            if len(items) < json_data["data"]["products"]["page_info"]["page_size"]:
                break

        except requests.RequestException as e:
            print(f'Ошибка при отпарвке запроса: {e}')
            try_count -= 1
            print("Осталось попыток: ", try_count)
            
            if try_count <= 0:
                break

    return result

reviews_item_quary = """
query getProductReviews($sku: String!, $pageSize: Int!) {
  productReviews: productReviews(sku: $sku, pageSize: $pageSize) {
    meta {
      h1
      title
      description
    }
    reviews {
      admin_answer
      review_comments {
        comment_id
        status_id
        store_id
        review_id
        customer_id
        nickname
        detail
        created_at
      }
      created_at
      customer_id
      detail
      entity_pk_value
      id
      nickname
      product {
        name
        url_image
        url_key
      }
      ratings {
        attribute_code
        id
        review_id
        value
      }
      review_entity
      review_status
      review_type
      store_id
      stores
      title
    }
  }
}
"""


def get_reviews_from_items(items: List[SearchItem]) -> List[Review]:

    r_ua = RandomUserAgent()

    result: List[Review] = []

    for item in items:
        ua_str = r_ua.get_random_desktop_agent()

        headers: dict = {
            "User-Agent": ua_str,
            "Origin": "https://www.rigla.ru",
            "Referer": f'https://www.rigla.ru/product?q={item.url_key}',
            "Host": "www.rigla.ru",
        }

        payload = {
        "query": reviews_item_quary,
        "variables": {
            "sku": item.sku,
            "pageSize": 200,
            },
        }

        response = requests.post(BASE_URL, headers=headers, json=payload)
        response.raise_for_status()
        json_data = response.json()

        if not json_data.get("data"):
            raise RuntimeError("Пришел не валидный json!", json_data)
        
        reviews = [Review.model_validate(review) for review in json_data["data"]["productReviews"]["reviews"]]
        result.extend(reviews)

    return result


if __name__ == "__main__":
    items = get_items_from_search_page("велгия")
    reviews = get_reviews_from_items(items)

    print(reviews)

