#functional_test\tests.py

import time
import unittest

from asgiref.typing import WebSocketAcceptEvent
from selenium import webdriver
from selenium.common import NoSuchElementException, WebDriverException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from django.test import LiveServerTestCase

MAX_WAIT = 5

class NewVisitorTest(LiveServerTestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
        self.browser.quit()

    def wait_for_row_in_list_table(self,row_text):
        start_time = time.time()
        while True:
            try:
                table = self.browser.find_element(By.ID, 'id_list_table')
                rows = table.find_elements(By.TAG_NAME, "tr")
                self.assertIn(row_text, [rox.text for rox in rows])
                return
            except (AssertionError, WebDriverException):
                if time.time() - start_time > MAX_WAIT:
                    raise
                time.sleep(0.5)

    def test_can_start_a_todo_list(self):
        # El usuario prueba una nueva app para hacer listas de pendientes
        # Entra a la pagina de inicio
        self.browser.get(self.live_server_url)

        # Revisa el titulo y encabezado de la pagina
        self.assertIn("To-Do", self.browser.title)
        header_text = self.browser.find_element(By.TAG_NAME, 'h1').text
        self.assertIn("To-Do", header_text)

        # La pagina invita al usuario a agregar un objeto a la lista
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        self.assertEqual(inputbox.get_attribute('placeholder'),"Enter a to-do item")

        # El usuario  ingresa "Comprar flores" en la caja de texto
        inputbox.send_keys("Comprar flores")

        # Cuando da ENTER, la pagina se actualiza y ahora e la pagina aparece:
        # '1: Comprar flores'
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table("1: Comprar flores")

        # Aun aparece un formulario para agregar otro objeto
        # Ingresa "Usar flores para hacer coronas"
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys("Usar flores para hacer coronas")

        # Cuando da ENTER, la pagina se actualiza y ahora e la pagina aparece:
        # '2: Usar flores para hacer coronas'
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table("2: Usar flores para hacer coronas")
        self.wait_for_row_in_list_table("1: Comprar flores")


# Una vez hecho esto, el usuario se va a dormir