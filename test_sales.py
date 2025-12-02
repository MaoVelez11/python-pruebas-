import unittest
from main import SalesManager # Asumiendo que tu archivo anterior se llama main.py

class TestSalesManager(unittest.TestCase):
    def test_logic_calculation(self):
        # Arrange (Preparar)
        manager = SalesManager()
        data = [{"id": 1, "product_name": "Test", "quantity": 2, "price": 100}]
        
        # Act (Actuar)
        manager.ingest_data(data)
        metrics = manager.get_metrics()
        
        # Assert (Verificar)
        self.assertEqual(metrics["total_revenue"], 200)
        self.assertEqual(metrics["valid_transactions"], 1)

if __name__ == '__main__':
    unittest.main()