import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By


class NewVisitorTest(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
        self.browser.quit()

    def check_for_row_in_list_table(self,row_text):
        table = self.browser.find_element(By.ID, 'id_list_table')
        rows = table.find_elements(By.TAG_NAME, "tr")
        self.assertIn(row_text, [rox.text for rox in rows])

    def test_can_start_a_todo_list(self):
        # El usuario prueba una nueva app para hacer listas de pendientes
        # Entra a la pagina de inicio
        self.browser.get('http://localhost:8000')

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
        time.sleep(2)

        table = self.browser.find_element(By.ID, "id_list_table")
        rows = table.find_elements(By.TAG_NAME, "tr")
        # self.assertTrue(
        #     any(row.text == "1: Comprar flores" for row in rows),
        #     "New to-do item did not appear in table"
        # )

        # Aun aparece un formulario para agregar otro objeto
        # Ingresa "Usar flores para hacer coronas"
        inputbox = self.browser.find_element(By.ID, 'id_new_item')
        inputbox.send_keys("Usar flores para hacer coronas")

        # Cuando da ENTER, la pagina se actualiza y ahora e la pagina aparece:
        # '2: Usar flores para hacer coronas'
        inputbox.send_keys(Keys.ENTER)
        time.sleep(2)

        table = self.browser.find_element(By.ID, "id_list_table")
        rows = table.find_elements(By.TAG_NAME, "tr")
        # self.assertTrue(
        #     any(row.text == "1: Comprar flores" for row in rows),
        #     "New to-do item did not appear in table"
        # )
        self.assertIn("2: Usar flores para hacer coronas", [row.text for row in rows])
        self.assertIn("1: Comprar flores", [row.text for row in rows])

        #Satisfecho, el usuario va a dormir







# La pagina se actualiza y ambos objetos aparecen en la lista

# Una vez hecho esto, el usuario se va a dormir

if __name__ == '__main__':
    unittest.main()