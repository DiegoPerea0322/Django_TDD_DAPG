import unittest
from selenium import webdriver

class NewVisitorTest(unittest.TestCase):
    def setUp(self):
        self.browser = webdriver.Firefox()

    def tearDown(self):
        self.browser.quit()

    def test_can_start_a_todo_list(self):
        # El usuario prueba una nueva app para hacer listas de pendientes
        # Entra a la pagina de inicio
        self.browser.get('http://localhost:8000')

        # Revisa el titulo y encabezado de la pagina
        self.assertIn("To-Do", self.browser.title)

        self.fail("Finish the test")

# La pagina invita al usuario a agregar un objeto a la lista

# El usuario  ingresa "Comprar flores" en la caja de texto

# Cuando da ENTER, la pagina se actualiza y ahora e la pagina aparece:
# '1: Comprar flores'

# Aun aparece un formulario para agregar otro objeto
# Ingresa "Usar flores para hacer coronas"

# La pagina se actualiza y ambos objetos aparecen en la lista

# Una vez hecho esto, el usuario se va a dormir

if __name__ == '__main__':
    unittest.main()