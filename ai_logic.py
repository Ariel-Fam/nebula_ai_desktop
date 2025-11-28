# # from groq import Groq
# # from dotenv import load_dotenv
# # import os
# # from langchain_community.chat_models import ChatOllama
# # from langchain.chains import ConversationChain
# # from langchain.memory import ConversationBufferMemory
# #
# #
# #
# #
# # class AiLogic:
# #
# #
# #
# #     def __init__(self):
# #
# #         self.llm = ChatOllama(model="llama3.1")
# #         self.memory = ConversationBufferMemory(memory_key="history", return_messages=True)
# #
# #         self.conversation_chain = ConversationChain(llm=self.llm, memory=self.memory)
# #
# #
# #
# #     def ai_chat(self, prompt):
# #
# #         chat = self.conversation_chain.predict(input=prompt)
# #         return chat
# #
# #
# #
# #
# #
#
#
# import flet as ft
# from langchain_community.chat_models import ChatOllama
# from langchain.chains import ConversationChain
# from langchain.memory import ConversationBufferMemory
#
# class AiLogic:
#     def __init__(self):
#         self.llm = ChatOllama(model="llama3.1")
#         self.memory = ConversationBufferMemory(memory_key="history", return_messages=True)
#         self.chain  = ConversationChain(llm=self.llm, memory=self.memory)
#
#     def chat(self, prompt: str) -> str:
#         return self.chain.predict(input=prompt)
#
# def main(page: ft.Page):
#
#     # 1️⃣ Instantiate once
#     ai = AiLogic()
#
#     chat_box = ft.TextField(expand=True, multiline=True)
#     history = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
#     send_button = ft.ElevatedButton("Send", on_click=lambda e: send_message())
#
#     def send_message():
#         user_text = chat_box.value.strip()
#         if not user_text:
#             return
#         # echo user
#         history.controls.append(ft.Text(f"You: {user_text}"))
#         chat_box.value = ""
#         page.update()
#
#         # 2️⃣ Run LLM in a worker so UI stays responsive
#         def call_ai():
#             reply = ai.chat(user_text)
#             # marshal back to UI thread
#
#             history.controls.append(ft.Text(f"AI: {reply}")),
#             page.update()
#
#         page.run_thread(call_ai)
#
#     page.add(
#         ft.Column(
#             [
#                 ft.Text("NoteMate Chat", size=24),
#                 history,
#                 ft.Row([chat_box, send_button], expand=True),
#             ],
#             expand=True,
#         )
#     )
#
# ft.app(target=main)
#
