#Екатерина Воронина, 38-ая когорта, инженер по тестированию, Финальный проект
import rent_request
import data

#создаем класс для тестирования API заказов
class TestOrderAPI:
    
    def setup_method(self):
        self.order_body = data.order_body.copy()
        self.track_number = None

 #Тест 1: проверка создания заказа  
    def test_create_order_success(self):
        create_response = rent_request.post_new_order(self.order_body)
        assert create_response.status_code == 201, (
            f"Ожидался код 201 при создании заказа, "
            f"получен {create_response.status_code}"
        )
     # Сохраняем трек номер для других тестов
        self.track_number = create_response.json().get("track")
        assert self.track_number is not None, "Трек-номер заказа не получен"

 #Тест 2: проверка, что заказ имеет трек-номер
    def test_order_has_track_number(self):
        # создаем заказ
        create_response = rent_request.post_new_order(self.order_body)
        assert create_response.status_code == 201
        
        # Сохраняем номер трека заказа
        track_number = create_response.json().get("track")
        
        # Проверяем что трек номер существует
        assert track_number is not None, "Трек-номер отсутствует в ответе"
        assert isinstance(track_number, int), "Трек-номер должен быть числом"
        
        # Сохраняем трек-номер для следующего теста
        self.track_number = track_number
    
 #Тест 3: Проверка получения заказа по существующему трек-номеру 
    def test_get_order_by_track_exists(self):
        #создаем заказ
        create_response = rent_request.post_new_order(self.order_body)
        assert create_response.status_code == 201
        
        track_number = create_response.json().get("track")
        assert track_number is not None
        
        # Выполнить запрос на получение заказа по треку заказа
        get_response = rent_request.get_order_by_track(track_number)
        
        # Проверяем, что код ответа равен 200
        assert get_response.status_code == 200, (
            f"Ожидался код 200 при получении заказа, "
            f"получен {get_response.status_code}"
        )
 #Тест 4: проверка структуры ответа при получении заказа   
    def test_get_order_response_has_correct_structure(self):
        #создаем заказ
        create_response = rent_request.post_new_order(self.order_body)
        assert create_response.status_code == 201
        
        track_number = create_response.json().get("track")
        assert track_number is not None
        
        #Получаем заказ по треку
        get_response = rent_request.get_order_by_track(track_number)
        assert get_response.status_code == 200
        
        #Проверяем структуру ответа
        response_json = get_response.json()
        assert "order" in response_json, "Ответ должен содержать поле 'order'"
        
        order_data = response_json["order"]
        assert order_data is not None, "Данные заказа не должны быть пустыми"
        assert "id" in order_data, "Заказ должен иметь поле 'id'"
        assert "firstName" in order_data, "Заказ должен иметь поле 'firstName'"
        assert "lastName" in order_data, "Заказ должен иметь поле 'lastName'"