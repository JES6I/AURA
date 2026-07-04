messages = self.conversation.last_messages()

response = self.llm.chat(messages)