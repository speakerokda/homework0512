from bank import Bank
class ATM:
    valid_account_types = ["debit", "credit", "saving"]
    def __init__(self, bank):
        self.bank = bank

    def show_accounts(self, client_name):
        client = self.bank.find_client(client_name)
        return client.accounts

    def validate_args(self, account_type, client_name, amount):
        if not isinstance(client_name, str):
            raise ValueError("Имя клиента должно быть строкой")
        if not isinstance(account_type, str) or account_type not in self.valid_account_types:
            raise ValueError("Некорректный тип счета")
        if not isinstance(amount, (int, float)):
            raise ValueError("Сумма должна быть числом")
        if amount <= 0:
            raise ValueError("Сумма должна быть больше нуля")
        
    def withdraw(self, client_name, account_type, amount):
        client = self.bank.find_client(client_name)
        if client is None:
            raise ValueError("Клиент не найден")
        account = client.get_account(account_type)
        if account is None:
            raise ValueError(f"У клиента нет счета данного типа")
        return account.withdraw(amount)

    def deposit(self, client_name, account_type, amount):
        client = self.bank.find_client(client_name)
        if client is None:
            raise ValueError("Клиент не найден")
        account = client.get_account(account_type)
        if account is None:
            raise ValueError(f"У клиента нет счета данного типа")
        return account.deposit(amount)