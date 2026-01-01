import tkinter as tk
from tkinter import ttk

class BackgroundManager:
    def __init__(self, main_frame):
        self.main_frame = main_frame
        self.style = ttk.Style()

        self.colors = {
            'Clear': {
                'main': '#6EC6FF',
                'frame': '#E3F2FD',
                'text': '#0D1B2A',
                'button_text': '#0D47A1'
            },
            'Clouds': {
                'main': '#B0BEC5',
                'frame': '#ECEFF1',
                'text': '#263238',
                'button_text': '#37474F'
            },
            'Rain': {
                'main': '#263238',
                'frame': '#37474F',
                'text': '#FFFFFF',
                'button_text': '#4FC3F7'
            },
            'Snow': {
                'main': '#FAFAFA',
                'frame': '#E0F7FA',
                'text': '#263238',
                'button_text': '#0288D1'
            },
            'Thunderstorm': {
                'main': '#1A237E',
                'frame': '#303F9F',
                'text': '#FFFFFF',
                'button_text': '#FFEB3B'
            },
            'Drizzle': {
                'main': '#4FC3F7',
                'frame': '#E1F5FE',
                'text': '#01579B',
                'button_text': '#0277BD'
            },
            'Mist': {
                'main': '#CFD8DC',
                'frame': '#ECEFF1',
                'text': '#37474F',
                'button_text': '#455A64'
            },
            'Haze': {
                'main': '#E0E0E0',
                'frame': '#F5F5F5',
                'text': '#424242',
                'button_text': '#616161'
            }
        }

    def update_background(self, condition):
        colors = self.colors.get(condition, self.colors['Clear'])

        self.style.configure('Main.TFrame', background=colors['main'])
        self.main_frame.configure(style='Main.TFrame')

        self.style.configure('TFrame', background=colors['frame'])
        self.style.configure('TLabel', background=colors['frame'], foreground=colors['text'])
        self.style.configure('TLabelframe', background=colors['frame'], foreground=colors['text'])
        self.style.configure('TLabelframe.Label', background=colors['frame'], foreground=colors['text'])

        self.style.configure(
            'TButton',
            background='#FFFFFF',
            foreground=colors['button_text'],
            font=('Segoe UI', 9, 'bold'),
            padding=6
        )
