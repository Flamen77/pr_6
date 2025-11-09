class DatabaseConnection:
    def __init__(self):
        self.__connection_string = ""
        self.__is_connected = False

    def connect(self, connection_string):
        self.__connection_string = connection_string
        self.__establish_connection()
        self.__is_connected = True

    def execute_query(self, query):
        if not self.__is_connected:
            raise Exception("Не підключено до бази даних")
        return self.__run_query(query)

    def __establish_connection(self):
        pass

    def __run_query(self, query):
        return f"Результат запиту: {query}"

class PaymentProcessor:
    def process_payment(self, amount, payment_method):
        if payment_method == "credit_card":
            return self.__process_credit_card(amount)
        elif payment_method == "paypal":
            return self.__process_paypal(amount)
        else:
            raise ValueError("Непідтримуваний спосіб оплати")

    def __process_credit_card(self, amount):
        return f"Оброблено кредитною карткою: {amount}"

    def __process_paypal(self, amount):
        return f"Оброблено через PayPal: {amount}"