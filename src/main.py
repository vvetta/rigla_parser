import os
import json
from datetime import datetime
from typing import List

from models import Review
from parser import get_items_from_search_page, get_reviews_from_items

OUTPUT_FOLDER="output/"

def save_to_json_file_prodigy(filename: str | None = None, reviews: List[Review] = [], phrase: str = ""):
    if not reviews:
        print("Отзывов нет! Файл не будет создан!")
        return

    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"apteka.ru-reviews_prodigy_{timestamp}_{phrase}.jsonl"

    with open(OUTPUT_FOLDER+filename, "w", encoding="utf-8") as file:
            for review in reviews:
                if len(review.ratings) >= 1:
                    record = {
                        "text": review.detail,
                        "meta": {
                            "rating": review.ratings[0].value,
                            "owner": review.nickname,
                            "id": review.id,
                        }
                    }
                else:
                    record = {
                    "text": review.detail,
                        "meta": {
                            "rating": "",
                            "owner": review.nickname,
                            "id": review.id,
                        }
                    }
                file.write(json.dumps(record, ensure_ascii=False) + '\n')
   
    print(f'Отзывы сохранены в файле: {filename}')

def save_to_json_file_label_studio(filename: str | None = None, reviews: List[Review] = [], phrase: str = ""):
    if not reviews:
        print("Отзывов нет! Файл не будет создан!")
        return
   
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"apteka.ru-reviews_label_studio_{timestamp}_{phrase}.jsonl"
   
    with open(OUTPUT_FOLDER+filename, "w", encoding="utf-8") as file:
        for review in reviews:
            if len(review.ratings) >= 1:
                record = {
                    "data": {
                        "text": review.detail,
                        "rating": review.ratings[0].value,
                        "owner": review.nickname,
                        "id": review.id,
                    }
                }
            else:
                record = {
                    "data": {
                        "text": review.detail,
                        "rating": "",
                        "owner": review.nickname,
                        "id": review.id,
                    }
                }
            file.write(json.dumps(record, ensure_ascii=False) + '\n')
    print(f'Отзывы сохранены в файле: {filename}')


def check_output_folder(folder_path: str):
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)


def main(product_name: str):
    check_output_folder(OUTPUT_FOLDER) 

    items = get_items_from_search_page(product_name)
    reviews = get_reviews_from_items(items)

    save_to_json_file_prodigy(reviews=reviews, phrase=product_name)
    save_to_json_file_label_studio(reviews=reviews, phrase=product_name)


if __name__ == "__main__":
    while True: 
        phrase = input("Введите препарат: ") 
        main(phrase)

