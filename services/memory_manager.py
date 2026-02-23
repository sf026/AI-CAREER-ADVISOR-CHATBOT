class MemoryManager:

    def __init__(self, max_messages=6):
        self.chat_history = []
        self.max_messages = max_messages

    def add_message(self, role, content):
        self.chat_history.append({"role": role, "content": content})
        if len(self.chat_history) > self.max_messages:
            self.chat_history.pop(0)

    def get_formatted_history(self):
        return "\n".join(
            f"{msg['role']}: {msg['content']}"
            for msg in self.chat_history
        )

    def clear_memory(self):
        self.chat_history = []