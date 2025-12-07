import configuration
import requests
import data

#создание нового заказа
def post_new_order(order_body):
    print(f"\n=== СОЗДАНИЕ ЗАКАЗА ===")
    print(f"URL: {configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH}")
    print(f"Тело запроса: {order_body}")
    
    response = requests.post(
        url=configuration.URL_SERVICE + configuration.CREATE_ORDER_PATH,
        json=order_body,
        headers=data.headers
    )
    
    print(f"Статус код: {response.status_code}")
    print(f"Тело ответа: {response.json()}")
    
    return response

#получение заказа по трек-номеру
def get_order_by_track(track):
    print(f"\n=== ПОЛУЧЕНИЕ ЗАКАЗА ПО ТРЕКУ ===")
    print(f"URL: {configuration.URL_SERVICE + configuration.GET_ORDER_BY_TRACK_PATH}")
    print(f"Трек-номер: {track}")
    
    params = {"t": track}
    response = requests.get(
        url=configuration.URL_SERVICE + configuration.GET_ORDER_BY_TRACK_PATH,
        params=params
    )
    
    print(f"Статус код: {response.status_code}")
    print(f"Тело ответа: {response.json()}")
    
    return response