#functional_test\tests.py

import time
import unittest
import os

from asgiref.typing import WebSocketAcceptEvent
from selenium import webdriver
from selenium.common import NoSuchElementException, WebDriverException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from django.contrib.staticfiles.testing import StaticLiveServerTestCase

MAX_WAIT = 5

class NewVisitorTest(StaticLiveServerTestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()
        if test_server := os.environ.get("TEST_SERVER"):
            self.live_server_url = "http://" + test_server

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

    def test_multiple_users_can_start_lists_at_different_urls(self):
        # Edith crea una nueva lista
        self.browser.get(self.live_server_url)
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys("Comprar plumas")
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table("1: Comprar plumas")

        # Edith se da cuenta que su lista tiene una URL unica
        edith_list_url = self.browser.current_url
        self.assertRegex(edith_list_url, "/lists/.+")

        # Un nuevo usuario llamado Francis visita el sitio
        ## Se borran las cookies del navegador, para iniciar una nueva session
        self.browser.delete_all_cookies()

        # Francis llega a la pagina de inicio, no hay rastro de la lista de Edith
        self.browser.get(self.live_server_url)
        page_text = self.browser.find_element(By.TAG_NAME, 'body').text
        self.assertNotIn("Comprar plumas", page_text)

        # Francis inicia su propia lista, ingresa su primer elemento
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys("Comprar leche")
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table("1: Comprar leche")

        # Francis obtiene su propia URL
        francis_list_url = self.browser.current_url
        self.assertRegex(francis_list_url, "/lists/.+")
        self.assertNotEqual(edith_list_url, francis_list_url)

        # Una vez mas no hay rastro de la lista de Edith
        page_text = self.browser.find_element(By.TAG_NAME, 'body').text
        self.assertNotIn("Comprar plumas", page_text)
        self.assertIn("Comprar leche", page_text)

    def test_layout_and_styling(self):
        # Edith va a la pagina de inicio
        self.browser.get(self.live_server_url)

        # La ventana del navegador de edith tiene un tamaño especifico
        self.browser.set_window_size(1024, 768)

        # Verifica que el formulario esta centrado y comienza una lista
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys("Prueba")
        inputbox.send_keys(Keys.ENTER)
        self.wait_for_row_in_list_table("1: Prueba")
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        self.assertAlmostEqual(
            inputbox.location['x'] + inputbox.size['width'] / 2,
            512,
            delta=10
        )