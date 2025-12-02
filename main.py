import logging
from dataclasses import dataclass
from typing import List, Dict, Optional
from datetime import datetime

# 1. CONFIGURACIÓN DE LOGS
# Un Senior no usa 'print' para errores, usa 'logging'.
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

# 2. MODELADO DE DATOS (DataClasses)
# Usamos @dataclass para definir estructuras de datos limpias y modernas.
@dataclass
class Transaction:
    id: int
    product_name: str
    quantity: int
    price: float
    timestamp: datetime

    @property
    def total_amount(self) -> float:
        """Propiedad calculada: precio * cantidad"""
        return self.price * self.quantity

# 3. LÓGICA DE NEGOCIO (Clase Gestora)
class SalesManager:
    def __init__(self):
        # Type Hinting: Decimos explícitamente que es una lista de Transaction
        self._transactions: List[Transaction] = []
        self._errors: List[str] = []

    def ingest_data(self, raw_data: List[Dict]) -> None:
        """Procesa datos crudos, valida y convierte a objetos."""
        for row in raw_data:
            try:
                self._validate_and_add(row)
            except ValueError as e:
                # Manejo de errores robusto: No detenemos el programa, logueamos el error.
                error_msg = f"Error procesando ID {row.get('id', 'Unknown')}: {str(e)}"
                self._errors.append(error_msg)
                logging.warning(error_msg)

    def _validate_and_add(self, row: Dict) -> None:
        """Método privado para validación unitaria."""
        if row['price'] < 0 or row['quantity'] < 0:
            raise ValueError("El precio y la cantidad deben ser positivos.")
        
        # Creación del objeto
        transaction = Transaction(
            id=row['id'],
            product_name=row['product_name'],
            quantity=row['quantity'],
            price=row['price'],
            timestamp=datetime.now()
        )
        self._transactions.append(transaction)

    def get_metrics(self) -> Dict[str, float]:
        """Calcula estadísticas usando List Comprehensions (Muy Pythonico)."""
        if not self._transactions:
            return {"total_revenue": 0.0, "average_ticket": 0.0}

        # Lógica funcional
        total_revenue = sum([t.total_amount for t in self._transactions])
        max_sale = max([t.total_amount for t in self._transactions])
        avg_ticket = total_revenue / len(self._transactions)

        return {
            "total_revenue": round(total_revenue, 2),
            "average_ticket": round(avg_ticket, 2),
            "max_sale_value": round(max_sale, 2),
            "valid_transactions": len(self._transactions),
            "failed_transactions": len(self._errors)
        }

# 4. EJECUCIÓN (Entry Point)
if __name__ == "__main__":
    # Simulación de datos que vienen de una API o Base de Datos
    # Nota: El tercer dato tiene un error intencional (precio negativo)
    raw_input = [
        {"id": 1, "product_name": "Laptop Pro", "quantity": 1, "price": 1200.50},
        {"id": 2, "product_name": "Mouse Wireless", "quantity": 5, "price": 25.00},
        {"id": 3, "product_name": "Teclado Roto", "quantity": 1, "price": -50.00}, 
        {"id": 4, "product_name": "Monitor 4K", "quantity": 2, "price": 450.00},
    ]

    print("--- INICIANDO PROCESAMIENTO ---")
    
    manager = SalesManager()
    manager.ingest_data(raw_input)
    
    metrics = manager.get_metrics()
    
    print("\n--- REPORTE FINAL ---")
    for k, v in metrics.items():
        print(f"{k.replace('_', ' ').title()}: {v}")