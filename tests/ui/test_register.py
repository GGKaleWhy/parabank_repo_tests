import pytest
import allure
from faker import Faker

from src.ui.pages.register_page import RegisterPage

fake = Faker()


@allure.feature("Authentication")
@allure.story("Registration")
@pytest.mark.ui
@pytest.mark.regression
class TestRegister:

    @allure.title("Successful registration with valid data")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_register_valid_user(self, driver):
        page = RegisterPage(driver)
        page.open()
        page.register(
            first_name=fake.first_name(),
            last_name=fake.last_name(),
            address=fake.street_address(),
            city=fake.city(),
            state=fake.state(),
            zip_code=fake.zipcode(),
            phone=fake.numerify("###-###-####"),
            ssn=fake.numerify("#########"),
            username=(fake.user_name() + fake.numerify("###"))[:20],
            password="Password1!",
        )
        assert page.is_registered, "Registration should succeed with valid data"

    @allure.title("Registration fails when username already exists")
    @allure.severity(allure.severity_level.NORMAL)
    def test_register_duplicate_username(self, driver):
        page = RegisterPage(driver)
        page.open()
        page.register(
            first_name="John",
            last_name="Smith",
            address="123 Main St",
            city="Anytown",
            state="Ohio",
            zip_code="45678",
            phone="614-555-0100",
            ssn="987654321",
            username="john",  # existing user
            password="demo",
        )
        assert not page.is_registered, "Duplicate username should fail registration"
