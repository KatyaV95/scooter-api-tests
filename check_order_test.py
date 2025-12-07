import rent_request
import data
#import configuration
#import requests

def test_create_order_and_get_by_track():
    order_body = data.order_body.copy()
    create_response = rent_request.post_new_order(order_body)
    
    assert create_response.status_code == 201
    
    track_number = create_response.json().get("track")
    assert track_number is not None
    
    print(f"Заказ успешно создан!")
    print(f"Трек-номер: {track_number}")


    get_response = rent_request.get_order_by_track(track_number)
    
    assert get_response.status_code == 200
    order_data = get_response.json().get("order")
    assert order_data is not None
    
    print(f"Тест пройден успешно!")
    print(f"Создан заказ с треком: {track_number}")
    print(f"Получен заказ с ID: {order_data.get('id')}")