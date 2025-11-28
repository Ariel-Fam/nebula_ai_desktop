import flet as ft
import os
import sys
from langchain_community.chat_models import ChatOllama
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory


class AiLogic:

    def __init__(self):

        self.llm = ChatOllama(model="llama3.1")
        self.memory = ConversationBufferMemory(memory_key="history", return_messages=True)

        self.conversation_chain = ConversationChain(llm=self.llm, memory=self.memory)

    def ai_chat(self, prompt):

        chat = self.conversation_chain.predict(input=prompt)
        return chat


def main(page: ft.Page):

    # Page Properties:

    page.bgcolor = ft.colors.TEAL_900
    page.window.width = 900
    page.window.height = 900
    page.window.max_width = 1200
    page.window.max_height = 900
    page.window.min_width = 900
    page.window.min_height = 700
    page.window.bgcolor = ft.colors.BLUE_ACCENT
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.ALWAYS
    page.title = "Personal ChatBot: 0110"
    page.window_bgcolor = ft.colors.BLUE_400

    # Question Response storage:

    response_columns = []

    bundle_dir = getattr(sys, "_MEIPASS", os.path.dirname(__file__))
    image_path = os.path.join(bundle_dir, "assets", "images")
    fonts_path = os.path.join(bundle_dir, "assets", "fonts")
    font = os.path.join(fonts_path, "freckle.ttf")

    page.fonts = {

        "freckle_face": f"{font}"
    }

    ai_logic = AiLogic()

    # Functions:

    def button_clicked(e):

        if not text_field.value or len(text_field.value) <= 2:
            response = ft.Markdown("""
                   Enter valid response.
                   """, width=300)
            response_columns.append(response)
            page.add(response)

        else:

            launch_narrative.rotate = 798
            launch_narrative.update()

            text_label_style_question = ft.TextStyle(
                size=20,
                color="white",  # Custom color (orange-red)
                weight=ft.FontWeight.W_700,
                italic=False,
                font_family="Impact",
                decoration=ft.TextDecoration.UNDERLINE,
                decoration_color=ft.colors.BLUE,
            )

            question_md = ft.TextField(value=text_field.value,
                                       selection_color="white",
                                       read_only=True, multiline=True,
                                       bgcolor=ft.colors.BLUE_GREY,
                                       label="Prompt",
                                       label_style=text_label_style_question, color="black")

            load_spinner = ft.Row(controls=[
                ft.ProgressRing(
                    width=30,
                    height=30,
                    stroke_width=7,
                    color=ft.colors.BLUE_400
                ),

                ft.Text(value="Loading Response",
                        font_family="freckle_face",
                        scale=1.4,
                        color="white"
                        )
            ], alignment=ft.MainAxisAlignment.CENTER, spacing=40)

            response_columns.append(load_spinner)
            page.add(load_spinner)

            nebula_mini_dir = os.path.join(image_path, "nebula_sidebar.png")
            ai_connection = ft.Image(nebula_mini_dir, width=140, height=140)

            ft.NavigationRailDestination()

            spinner_row = ft.Row(controls=[
                ai_connection,
            ], alignment=ft.MainAxisAlignment.CENTER)

            if text_field.value:

                # Set UP Ai Chat:

                text = ai_logic.ai_chat(prompt=text_field.value)

                text_label_style = ft.TextStyle(
                    size=24,
                    color="white",  # Custom color (orange-red)
                    weight=ft.FontWeight.W_700,
                    italic=False,
                    font_family="Impact",
                    decoration=ft.TextDecoration.UNDERLINE,
                    decoration_color=ft.colors.BLUE,

                )
                response_md = ft.TextField(value=text, selection_color="white",
                                           read_only=True,
                                           multiline=True,
                                           bgcolor="blue", label="Ai Response",
                                           label_style=text_label_style,
                                           color="black")

                response_column = ft.Column(controls=[

                    question_md,
                    spinner_row,
                    response_md
                ], alignment=ft.MainAxisAlignment.CENTER, spacing=20)

                # Add response columns to response_columns list:

                response_columns.append(response_column)
                page.add(response_column)

        # Clear Text field
        text_field.value = ""
        text_field.focus()
        text_field.update()

        # Update the Pages:
        page.update()

    # Clear all the responses and refresh the page:

    def clear_responses(e):
        for columns in response_columns:
            page.controls.remove(columns)
        response_columns.clear()
        page.update()

    # Widgets:

    text_label_style = ft.TextStyle(
        size=24,
        color="black",  # Custom color (orange-red)
        weight=ft.FontWeight.W_700,
        italic=False,
        font_family="Impact",

    )

    launch_dir = os.path.join(image_path, "Space Pointer Logo.png")
    nebula_dir = os.path.join(image_path, "main_logo.png")

    text_field = ft.TextField(label="PROMPT", width=700, multiline=True, selection_color="orange",
                              bgcolor="white", color="black", tooltip="Enter a Prompt for the Ai",
                              label_style=text_label_style)

    prompt_button = ft.IconButton(icon=ft.icons.SCREEN_SEARCH_DESKTOP_ROUNDED,
                                  icon_size=70,
                                  hover_color="black",
                                  on_click=button_clicked,
                                  tooltip="Send Prompt to LLM",
                                  icon_color="yellow")

    launch_narrative = ft.Image(launch_dir,
                                width=150,
                                height=150,
                                rotate=0,
                                animate_rotation=ft.Animation(duration=4000000, curve=ft.AnimationCurve.LINEAR))

    nebula_logo = ft.Image(nebula_dir, width=100, height=100)

    clear_button = ft.ElevatedButton("Clear All Responses", bgcolor=ft.colors.DEEP_ORANGE_ACCENT_700,
                                     color="white",
                                     tooltip="Clear Responses",
                                     on_click=clear_responses,
                                     elevation=4,
                                     icon_color="white",
                                     icon=ft.icons.DELETE_SWEEP_ROUNDED
                                     )

    # Rows:

    logo_row = ft.Row(controls=[
        nebula_logo,
        launch_narrative
    ], alignment=ft.MainAxisAlignment.CENTER)

    nebula_text = ft.Text("Nebula Ai",
                          font_family="freckle_face",
                          scale=2.4,
                          color="yellow",
                          offset=(6.7, 0))

    entry_button_row = ft.Row(controls=[
        ft.Row(controls=[text_field], alignment=ft.MainAxisAlignment.CENTER),
        prompt_button
    ], alignment=ft.MainAxisAlignment.CENTER)

    clear_button_row = ft.Row(controls=[
        clear_button
    ], alignment=ft.MainAxisAlignment.CENTER)

    # Main Column:

    main_column = ft.Column(controls=[
        logo_row,
        nebula_text,
        entry_button_row,
        clear_button_row
    ], spacing=24)

    # Packing Station:

    page.add(main_column)

    # Update Section:

    page.update()


if __name__ == "__main__":
    ft.app(target=main, assets_dir="assets")

