from datetime import datetime
from typing import List, Dict

# 1. EXCEPCIÓN PERSONALIZADA (Nivel Senior)
# Crear tus propios errores demuestra que sabes controlar el flujo.
class InsufficientFundsError(Exception):
    pass

class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0.0):
        self.owner = owner
        # El guion bajo (_) indica que es "privado". 
        # No se debe modificar directamente desde fuera (Encapsulamiento).
        self._balance = initial_balance
        self._transaction_history: List[Dict] = []
        self._add_transaction("Cuenta abierta", initial_balance)

    # 2. DECORADOR PROPERTY (Nivel Senior)
    # Permite leer el saldo como variable, pero impide modificarlo directamente.
    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        """Ingresa dinero validando que sea positivo."""
        if amount <= 0:
            raise ValueError("El monto a depositar debe ser positivo.")
        
        self._balance += amount
        self._add_transaction("Depósito", amount)
        print(f"✅ Depósito exitoso. Nuevo saldo: ${self._balance}")

    def withdraw(self, amount: float) -> None:
        """Retira dinero validando fondos suficientes."""
        if amount <= 0:
            raise ValueError("El monto a retirar debe ser positivo.")
        
        if amount > self._balance:
            # Aquí lanzamos nuestra excepción personalizada
            raise InsufficientFundsError(f"Fondos insuficientes. Tienes: ${self._balance}")

        self._balance -= amount
        self._add_transaction("Retiro", -amount)
        print(f"✅ Retiro exitoso. Nuevo saldo: ${self._balance}")

    def _add_transaction(self, type_str: str, amount: float) -> None:
        """Método privado para registrar historial."""
        record = {
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": type_str,
            "amount": amount,
            "balance_after": self._balance
        }
        self._transaction_history.append(record)

    def get_statement(self) -> None:
        """Imprime un estado de cuenta formateado."""
        print(f"\n--- ESTADO DE CUENTA: {self.owner} ---")
        for t in self._transaction_history:
            # Formateo visual limpio
            print(f"[{t['date']}] {t['type']:<15} | Monto: ${t['amount']:>8.2f} | Saldo: ${t['balance_after']:>8.2f}")
        print("---------------------------------------")


# --- 3. EJECUCIÓN (Prueba de Robustez) ---
if __name__ == "__main__":
    try:
        # A. Crear cuenta
        mi_cuenta = BankAccount("Mao Velez", 1000)

        # B. Operaciones normales
        mi_cuenta.deposit(500)
        mi_cuenta.withdraw(200)

        # C. Intento de Hackeo (Modificar saldo directo)
        # Esto es lo que el entrevistador quiere ver que sabes:
        # mi_cuenta.balance = 1000000  <-- Esto daría error gracias al @property

        # D. Provocar un error a propósito (Manejo de errores)
        print("\nIntentando retirar más de lo que tengo...")
        mi_cuenta.withdraw(5000) # Esto saltará al bloque 'except'

    except ValueError as e:
        print(f"❌ Error de valor: {e}")
    except InsufficientFundsError as e:
        print(f"⚠️ Alerta de Fondos: {e}")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

    # E. Ver historial final
    mi_cuenta.get_statement()