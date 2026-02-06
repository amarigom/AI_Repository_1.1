from langchain_core.messages import trim_messages

class MemoryManager:
    """Gestiona el historial de mensajes limitando el contexto."""
    def __init__(self):
        self.history = []

    def add_message(self, role, content):
        self.history.append({"role": role, "content": content})
        # Mantener solo las últimas 3 interacciones (6 mensajes: user + ai)
        if len(self.history) > 6:
            self.history = self.history[-6:]

    def get_history_string(self):
        return "\n".join([f"{m['role']}: {m['content']}" for m in self.history])