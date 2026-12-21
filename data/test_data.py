class TestData:
    BASE_URL = "https://www.saucedemo.com/"

    # Credenciais
    STANDARD_USER = "standard_user"
    LOCKED_USER = "locked_out_user"
    PASSWORD = "secret_sauce"

    # Mensagens e validações esperadas
    INVENTORY_URL_PART = "/inventory.html"
    INVENTORY_TITLE = "Products"
    LOCKED_USER_ERROR = "Epic sadface: Sorry, this user has been locked out."
    ORDER_CONFIRMATION_MSG = "Thank you for your order!"

    # Filtro de ordenação
    SORT_LOW_TO_HIGH = "lohi"

    # Dados do cliente para o Checkout (CT04)
    FIRST_NAME = "Paula"
    LAST_NAME = "Bizarro"
    POSTAL_CODE = "3720-000"