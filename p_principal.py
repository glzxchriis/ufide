import unittest
import time
import psutil
from MaquinadeCafe import MaquinadeCafe
import json
import csv
import os


pid = os.getpid()
print(f'PID : {pid}')


class TestUnitarios(unittest.TestCase):
    """Pruebas unitarias para métodos individuales de la Máquina de Café"""

    def setUp(self):
        self.maquina = MaquinadeCafe()

    def test_encender_maquina(self):
        resultado = self.maquina.encender_máquina()
        self.assertEqual(resultado["Code"], 1)
        self.assertTrue(self.maquina.verificar_encendido())

    def test_mantenimiento(self):
        resultado = self.maquina.mantenimiento(agua=1000, leche=500, cafe=500, chocolate=300)
        self.assertEqual(resultado["Code"], 1)
        estado = self.maquina.estado()
        self.assertEqual(estado["Agua disponible"], 1000)

    def test_verificar_reservas_suficientes(self):
        receta = {"agua_ml": 100, "cafe_g": 50, "leche_g": 0, "chocolate_g": 0}
        resultado = self.maquina.verificar_reservas(receta)
        self.assertEqual(resultado["Code"], 1)

    def test_verificar_reservas_insuficientes(self):
        receta = {"agua_ml": 99999, "cafe_g": 9999}
        resultado = self.maquina.verificar_reservas(receta)
        self.assertEqual(resultado["Code"], 0)



class TestIntegracion(unittest.TestCase):
    """Prueba el flujo completo de encender, preparar bebida y actualizar reservas"""

    def setUp(self):
        self.maquina = MaquinadeCafe()
        self.maquina.encender_máquina()

    def test_flujo_preparar_bebida(self):
        receta = {"agua_ml": 100, "cafe_g": 30, "leche_g": 10, "chocolate_g": 0}
        reservas_iniciales = self.maquina.estado()["Agua disponible"]

        resultado = self.maquina.preparar_bebida(receta)
        time.sleep(0.5)
        self.assertEqual(resultado["Code"], 1)

        reservas_finales = self.maquina.estado()["Agua disponible"]
        self.assertLess(reservas_finales, reservas_iniciales)


class TestCajaNegra(unittest.TestCase):
    """Pruebas de entradas/salidas sin conocer la implementación interna"""

    def setUp(self):
        self.maquina = MaquinadeCafe()

    def test_bebida_existente(self):
        resultado = self.maquina.obtener_receta("Expreso", 0)
        self.assertIsInstance(resultado, dict)
        self.assertNotIn("error", resultado)

    def test_bebida_inexistente(self):
        resultado = self.maquina.obtener_receta("Café_Turco", 0)
        self.assertIn("error", resultado)
        self.assertEqual(resultado["error"], "La bebida no está disponible")



class TestCajaBlanca(unittest.TestCase):
    """Prueba de condiciones internas y errores controlados"""

    def setUp(self):
        self.maquina = MaquinadeCafe()

    def test_actualizar_reservas_con_falta(self):
        receta = {"agua_ml": 999999, "cafe_g": 99999}
        resultado = self.maquina.actualizar_reservas(receta)
        # La función retorna mensaje de falta de materia prima
        self.assertEqual(resultado["Code"], 0)



class TestRendimiento(unittest.TestCase):
    """Mide tiempo de ejecución y uso de CPU/memoria"""

    def setUp(self):
        self.maquina = MaquinadeCafe()
        self.maquina.encender_máquina()

    def test_rendimiento_preparar_bebidas(self):
        proceso = psutil.Process()
        inicio = time.time()

        for _ in range(200):
            receta = {"agua_ml": 10, "cafe_g": 5}
            self.maquina.preparar_bebida(receta)

        duracion = time.time() - inicio
        cpu = proceso.cpu_percent(interval=0.1)
        mem = proceso.memory_info().rss / (1024 * 1024)

        print("\n--- Rendimiento ---")
        print(f"Tiempo total: {duracion:.2f}s")
        print(f"Uso CPU: {cpu}%")
        print(f"Memoria: {mem:.2f} MB")

        self.assertLess(duracion, 5.0, "Demasiado lento en preparar bebidas")



if __name__ == "__main__":
    print("=== Iniciando Validación del Software de la Máquina de Café ===")
    unittest.main(verbosity=2)
