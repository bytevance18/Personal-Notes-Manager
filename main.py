#Notes Manager Application

import tkinter as tk
from tkinter import messagebox
from notes import add_note,view_notes,count_notes,search_note,clear_notes,delete_note
import customtkinter as ctk
from PIL import Image,ImageTk
from asset_loader import AssetLoader

#Main application window and page controller
class NotesApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.asset_loader = AssetLoader()

        #Color palettes for dark and light modes
        self.themes = {
            "dark": {
                "app_bg": "#181825",
                "sidebar": "#242438",
                "main": "#242438",
                "card": "#313244",
                "secondary_card": "#3B3D52",
                "text": "#CDD6F4",
                "muted": "#A6ADC8",
                "accent": "#89B4FA",
                "hover": "#45475A",
                "border": "#45475A",
                "accent_hover": "#3869B3",
                "on_accent": "#181825",
                "input_bg": "#1E1E2E",
                "input_border": "#45475A",
            },
            "light": {
                "app_bg": "#EAE7DE",
                "sidebar": "#E5E0D5",
                "main": "#E5E0D5",
                "card": "#F1EEE6",
                "secondary_card": "#E5E0D5",
                "text": "#292824",
                "muted": "#77736B",
                "accent": "#C87555",
                "hover": "#D6CFC2",
                "border": "#D1CABE",
                "accent_hover": "#B45F43",
                "on_accent": "#F1EEE6",
                "input_bg": "#F1EEE6",
                "input_border": "#D1CABE",
            }
        }

        #Cohesive 3-role font system (display, UI body, editorial accents)
        self.fonts = {
            "brand": ("Poppins",24,"bold"),
            "nav": ("Segoe UI",15,"bold"),
            "page_title": ("Poppins",31,"bold"),
            "page_subtitle": ("Georgia",17),
            "page_subtitle_sm": ("Georgia",16),
            "section_title": ("Poppins",18,"bold"),
            "card_title": ("Poppins",16,"bold"),
            "stat_number": ("Poppins",31,"bold"),
            "hero_title": ("Poppins",23,"bold"),
            "body": ("Segoe UI",14),
            "body_sm": ("Segoe UI",13),
            "input": ("Segoe UI",14),
            "button": ("Segoe UI",14,"bold"),
            "meta": ("Georgia",11,"italic"),
            "editorial": ("Georgia",16,"italic"),
        }

        self.current_theme = "dark"
        self.colors = self.themes[self.current_theme]
        ctk.set_appearance_mode(self.current_theme)

        self.title("Personal Notes Manager")

        #Generate multi-size .ico from PNG for the window and top-level dialogs
        img = Image.open("notepad-favicon.png")
        img.save("notepad-icon.ico",format="ICO",sizes=[(16,16),(32,32),(48,48),(64,64)])
        self.iconbitmap("notepad-icon.ico")

        self.minsize(1280,650)

        #Maximize after initial draw so Windows zoom state applies reliably
        self.after(100,lambda:self.state("zoomed"))
        self.configure(fg_color=self.colors["app_bg"])

        self.create_sidebar()
        self.create_main_frame()
        self.create_sidebar_title()

        self.nav_buttons = {}

        #Sidebar navigation buttons
        self.create_nav_button("              Home 🏠",self.show_home)
        self.create_nav_button("           Add Notes ➕",self.show_add_notes)
        self.create_nav_button("          View Notes 📄",self.show_notes)
        self.create_nav_button("         Search Notes 🔍",self.show_search_notes)
        self.create_nav_button("         Delete Notes 🗑️",self.show_delete_notes)
        self.create_nav_button("        Clear All Notes 🧹",self.show_clear_notes)
        self.create_nav_tagline()

        #Default landing page
        self.show_home()

        #Keyboard suggestion navigation state for Search Notes
        self.selected_suggestion = -1
        self.suggestion_buttons = []

    #Sidebar frame setup
    def create_sidebar(self):
        self.sidebar = ctk.CTkFrame(self,width=250,fg_color=self.colors["sidebar"])
        self.sidebar.pack(side="left",fill="y",pady=10,padx=10)
        self.sidebar.pack_propagate(False)

    #Main workspace frame setup
    def create_main_frame(self):
        self.main_frame = ctk.CTkFrame(self,fg_color=self.colors["main"])
        self.main_frame.pack(side="right",fill="both",expand=True,padx=15,pady=15)

    #Safely clear the current page before loading another one
    def clear_main_frame(self):
        #Move focus away from widgets that are about to be destroyed
        self.focus_set()

        for widget in self.main_frame.winfo_children():
            widget.destroy()

    def create_sidebar_title(self):
        self.sidebar_title = ctk.CTkLabel(self.sidebar,text="Notes Manager",font=self.fonts["brand"],
                                          text_color=self.colors["text"])
        self.sidebar_title.pack(pady=(30,25),padx=8)

    def create_nav_button(self,label_text,cmnd):
        self.button = ctk.CTkButton(self.sidebar,text=label_text,command=cmnd,corner_radius=8,font=self.fonts["nav"],
                                    width=200,height=42,border_width=0,anchor="w",fg_color=self.colors["card"],
                                    text_color=self.colors["text"],hover_color=self.colors["hover"])
        self.button.pack(padx=15,pady=13,side="top",anchor="center")
        self.nav_buttons[label_text] = self.button

    #Footer branding, divider, and theme toggle in the sidebar
    def create_nav_tagline(self):
        self.nav_footer_frame = ctk.CTkFrame(self.sidebar,width=210,height=120,fg_color="transparent",corner_radius=0)
        self.nav_footer_frame.pack(side="bottom",fill="x",pady=(0,20))
        self.nav_footer_frame.pack_propagate(False)

        self.nav_label = ctk.CTkLabel(self.nav_footer_frame,text="A little space for every thought.",
                                      font=("Georgia",12,"italic"),text_color=self.colors["muted"],
                                      justify="left",wraplength=190)
        self.nav_label.pack(pady=(0,12),padx=(0,10),anchor="center",side="bottom")

        self.nav_title_label = ctk.CTkLabel(self.nav_footer_frame,text="Personal Notes Manager",
                                            font=("Georgia",17,"bold"),text_color=self.colors["text"])
        self.nav_title_label.pack(pady=(0,5),padx=(0,0),anchor="center",side="bottom")

        self.nav_divider = ctk.CTkFrame(self.nav_footer_frame,width=200,height=2,
                                        fg_color=self.colors["border"],corner_radius=0)
        self.nav_divider.pack(pady=(0,12),padx=(0,10),anchor="center",side="bottom")

        self.theme_switch = ctk.CTkSwitch(self.nav_footer_frame,width=35,height=30,corner_radius=8,
                                          text="☀️",text_color="#D6B96C",border_width=1,border_color=self.colors["border"],
                                          progress_color=self.colors["accent"],button_color=self.colors["text"],
                                          button_hover_color=self.colors["accent_hover"],command=self.toggle_theme)
        self.theme_switch.pack(side="bottom",anchor="e",padx=(0,20),pady=(0,12))

    #Highlight the active navigation button and reset inactive ones
    def set_active_page(self,section):
        self.active_page = section.strip()

        for name,button in self.nav_buttons.items():
            if self.active_page == name.strip():
                button.configure(width=204,height=46,fg_color=self.colors["accent"],
                                 text_color=self.colors["on_accent"],hover_color=self.colors["accent_hover"],
                                 border_color=self.colors["accent_hover"],border_width=1.3)
            else:
                button.configure(width=200,height=42,fg_color=self.colors["card"],hover_color=self.colors["hover"],
                                 text_color=self.colors["text"],border_width=0)

    #Switch between dark and light themes while keeping form/search drafts intact
    def toggle_theme(self):
        if self.theme_switch.get() == 1:
            self.current_theme = "light"
            icon = "🌙"
            icon_color = "#6B789B"
        else:
            self.current_theme = "dark"
            icon = "☀️"
            icon_color = "#D6B96C"

        self.colors = self.themes[self.current_theme]
        ctk.set_appearance_mode(self.current_theme)

        if hasattr(self.asset_loader,"set_theme"):
            self.asset_loader.set_theme(self.current_theme)

        self.theme_switch.configure(border_color=self.colors["border"],progress_color=self.colors["accent"],
                                     button_color=self.colors["text"],button_hover_color=self.colors["accent_hover"],
                                     text=icon,text_color=icon_color)

        self.configure(fg_color=self.colors["app_bg"])
        self.sidebar.configure(fg_color=self.colors["sidebar"])
        self.main_frame.configure(fg_color=self.colors["main"])

        #Update persistent sidebar widgets
        self.sidebar_title.configure(text_color=self.colors["text"])
        self.nav_label.configure(text_color=self.colors["muted"])
        self.nav_title_label.configure(text_color=self.colors["text"])
        self.nav_divider.configure(fg_color=self.colors["border"])
        self.set_active_page(getattr(self,"active_page","Home 🏠"))

        #Snapshot unfinished input before destroying the current page
        active_page = getattr(self,"active_page","Home 🏠")
        note_title = ""
        note_content = ""
        search_keyword = ""

        if active_page == "Add Notes ➕":
            note_title = self.form_entry.get()
            note_content = self.note_textbox.get("1.0","end-1c")
        elif active_page == "Search Notes 🔍":
            search_keyword = self.search_entry.get()

        #Rebuild active page with the new theme palette
        pages = {
            "Home 🏠": self.show_home,
            "Add Notes ➕": self.show_add_notes,
            "View Notes 📄": self.show_notes,
            "Search Notes 🔍": self.show_search_notes,
            "Delete Notes 🗑️": self.show_delete_notes,
            "Clear All Notes 🧹": self.show_clear_notes
        }
        pages.get(active_page,self.show_home)()

        #Restore draft input after rebuilding
        if active_page == "Add Notes ➕":
            self.form_entry.insert(0,note_title)
            self.note_textbox.insert("1.0",note_content)
        elif active_page == "Search Notes 🔍" and search_keyword:
            self.search_entry.insert(0,search_keyword)
            self.search_notes()

    #Render overlapping full-width wave banner with a slightly raised wave
    def header_wave_method(self,title,subtitle,pady=(28,16)):
        if hasattr(self,"header_canvas") and self.header_canvas.winfo_exists():
            self.header_canvas.destroy()

        wave_ctk = self.asset_loader.get("header_wave",size=(1200,120))
        wave_pil = wave_ctk._light_image if self.current_theme == "light" else wave_ctk._dark_image

        if wave_pil is None:
            wave_pil = wave_ctk._dark_image or wave_ctk._light_image

        #Fade alpha so the wave sits softly behind the heading
        wave_rgba = wave_pil.convert("RGBA")
        alpha = wave_rgba.getchannel("A").point(lambda p:int(p * 0.7))
        wave_rgba.putalpha(alpha)

        canvas_h = 205
        ribbon_h = 205
        wave_y = max(canvas_h - ribbon_h - 0,0)

        self.header_canvas = tk.Canvas(
            self.main_frame,
            height=canvas_h,
            bg=self.colors["main"],
            highlightthickness=0,
            bd=0
        )
        self.header_canvas.pack(fill="x",padx=0,pady=pady)

        self._last_wave_w = 0
        bg_rgb = tuple(
            int(self.colors["main"].lstrip("#")[i:i+2],16)
            for i in (0,2,4)
        )

        def _render_at_width(w):
            w = max(int(w),1)

            if w == self._last_wave_w:
                return

            self._last_wave_w = w
            cx = w // 2

            bg_layer = Image.new("RGBA",(w,canvas_h),bg_rgb + (255,))
            fitted_wave = wave_rgba.resize(
                (w,ribbon_h),
                Image.Resampling.LANCZOS
            )

            bg_layer.paste(fitted_wave,(0,wave_y),fitted_wave)
            blended = bg_layer.convert("RGB")

            #Keep PhotoImage reference on self to prevent garbage collection
            self._wave_photo = ImageTk.PhotoImage(blended)

            self.header_canvas.delete("all")
            self.header_canvas.create_image(
                cx,
                canvas_h // 2,
                image=self._wave_photo
            )

            self.header_canvas.create_text(
                cx,75,
                text=title,
                font=self.fonts["page_title"],
                fill=self.colors["accent"]
            )

            lines = subtitle.split("\n")

            if len(lines) == 1:
                self.header_canvas.create_text(
                    cx,135,
                    text=subtitle,
                    font=self.fonts["page_subtitle"],
                    fill=self.colors["muted"]
                )
            else:
                self.header_canvas.create_text(
                    cx,125,
                    text=lines[0],
                    font=self.fonts["page_subtitle_sm"],
                    fill=self.colors["muted"]
                )

                self.header_canvas.create_text(
                    cx,155,
                    text="\n".join(lines[1:]),
                    font=self.fonts["page_subtitle_sm"],
                    fill=self.colors["muted"]
                )

        def _on_configure(event):
            _render_at_width(event.width)

        self.header_canvas.bind("<Configure>",_on_configure)

        self.main_frame.update_idletasks()
        initial_w = self.header_canvas.winfo_width()

        if initial_w <= 1:
            initial_w = self.main_frame.winfo_width()

        _render_at_width(initial_w)

    #Home dashboard page
    def show_home(self):
        self.set_active_page("Home 🏠")
        self.clear_main_frame()
        self.header_wave_method("Welcome To Notes Manager","Organise your thoughts, one note at a time.",pady=(28,18))

        self.content_frame = ctk.CTkFrame(self.main_frame,fg_color="transparent")
        self.content_frame.pack(fill="both",expand=True,pady=(10,0))

        self.left_frame = ctk.CTkFrame(self.content_frame,fg_color="transparent")
        self.left_frame.pack(fill="both",expand=True,padx=20,pady=10,side="left")

        self.dashboard_frame = ctk.CTkFrame(self.content_frame,width=350,fg_color="transparent")
        self.dashboard_frame.pack(fill="both",side="right")
        self.dashboard_frame.pack_propagate(False)

        self.create_stats_card()
        self.create_recent_notes()
        self.create_hero_card()

    def create_stats_card(self):
        self.container = ctk.CTkFrame(self.left_frame,width=280,height=135,corner_radius=12,
                                      fg_color=self.colors["card"],border_width=1,border_color=self.colors["border"])
        self.container.pack(padx=20,pady=0,anchor="w")
        self.container.pack_propagate(False)

        self.container_head = ctk.CTkLabel(self.container,text="Total Notes",font=self.fonts["section_title"],
                                           text_color=self.colors["text"])
        self.container_head.pack(pady=(13,2),padx=20,anchor="w",fill="x")

        self.container_count = ctk.CTkLabel(self.container,text=f"{count_notes()}",font=self.fonts["stat_number"],
                                            text_color=self.colors["accent"])
        self.container_count.pack(padx=20,pady=(0,2),anchor="w",fill="x")

        self.subtitle = ctk.CTkLabel(self.container,text="Notes saved in your collection",
                                     font=self.fonts["body_sm"],text_color=self.colors["muted"])
        self.subtitle.pack(padx=20,pady=(0,5),anchor="w",fill="x")

    def create_recent_notes(self):
        all_notes = view_notes()
        display = all_notes[-3:][::-1]

        if len(display) <= 2:
            self.recent_frame = ctk.CTkFrame(self.left_frame,fg_color=self.colors["card"],corner_radius=12,
                                             border_width=1,border_color=self.colors["border"],height=450)
            self.recent_frame.pack(fill="x",padx=20,pady=(12,5))
        else:
            self.recent_frame = ctk.CTkScrollableFrame(self.left_frame,fg_color=self.colors["card"],corner_radius=12,
                                                       border_width=1,border_color=self.colors["border"],
                                                       scrollbar_fg_color=self.colors["main"],
                                                       scrollbar_button_color=self.colors["border"],
                                                       scrollbar_button_hover_color=self.colors["accent"],height=450)
            self.recent_frame.pack(fill="both",padx=20,pady=(12,5))

        self.recent_heading_frame = ctk.CTkFrame(self.recent_frame,fg_color="transparent")
        self.recent_heading_frame.pack(fill="x",padx=15,pady=(8,12))

        self.recent_heading = ctk.CTkLabel(self.recent_heading_frame,text="Recent Notes",
                                           font=self.fonts["section_title"],text_color=self.colors["text"])
        self.recent_heading.pack(side="left",pady=(0,3))

        self.view_all_button = ctk.CTkButton(self.recent_heading_frame,text="View All →",width=90,height=26,
                                             font=("Segoe UI",13,"bold"),fg_color="transparent",
                                             text_color=self.colors["accent"],hover_color=self.colors["border"],
                                             corner_radius=6,command=self.show_notes)
        self.view_all_button.pack(side="right")

        if len(all_notes) == 0:
            self.home_empty_img = self.asset_loader.get("home_empty",size=(110,110))
            self.home_empty_label = ctk.CTkLabel(self.recent_frame,text="",image=self.home_empty_img,
                                                  fg_color="transparent")
            self.home_empty_label.pack(pady=(0,0),anchor="center")

            self.note_label = ctk.CTkLabel(self.recent_frame,text="No notes yet!",font=self.fonts["hero_title"],
                                           fg_color="transparent",text_color=self.colors["text"],justify="center")
            self.note_label.pack(pady=(5,0),anchor="center")

            self.divider_frame = ctk.CTkFrame(self.recent_frame,width=55,height=3,
                                              fg_color=self.colors["accent"],corner_radius=2)
            self.divider_frame.pack(pady=5,anchor="center")

            self.descriptive_text = ctk.CTkLabel(self.recent_frame,
                                                 text="Your saved notes will appear here once you start writing.",
                                                 font=self.fonts["editorial"],text_color=self.colors["muted"],
                                                 fg_color="transparent",wraplength=300,justify="center")
            self.descriptive_text.pack(pady=(2,20),anchor="center")

            self.view_all_button.pack_forget()

        else:
            recent_cards = []

            for note in display:
                self.recent_note_card = ctk.CTkFrame(self.recent_frame,fg_color=self.colors["secondary_card"],
                                                     corner_radius=10,border_width=1,border_color=self.colors["border"])
                self.recent_note_card.pack(fill="x",padx=15,pady=6)
                recent_cards.append(self.recent_note_card)

                lines = note.split("\n")
                timestamp_title = lines[0]
                content = "\n".join(lines[1:]).replace("Content:","").strip()

                if len(content) > 100:
                    content = content[:100] + "..."

                timestamp,title = timestamp_title.split(" Title: ",1)

                self.recent_note_title_label = ctk.CTkLabel(self.recent_note_card,text=title,
                                                            font=self.fonts["card_title"],text_color=self.colors["accent"],
                                                            anchor="w",justify="left",wraplength=450)
                self.recent_note_title_label.pack(fill="x",padx=12,pady=(10,4))

                self.recent_note_content_label = ctk.CTkLabel(self.recent_note_card,text=content,
                                                              font=self.fonts["body_sm"],text_color=self.colors["text"],
                                                              anchor="w",justify="left",wraplength=450)
                self.recent_note_content_label.pack(fill="x",padx=12,pady=(2,5))

                self.recent_note_timestamp_label = ctk.CTkLabel(self.recent_note_card,text=timestamp.strip(),
                                                                font=self.fonts["meta"],text_color=self.colors["muted"],
                                                                anchor="e")
                self.recent_note_timestamp_label.pack(fill="x",padx=12,pady=(2,9))

    def create_hero_card(self):
        self.hero_frame = ctk.CTkFrame(self.dashboard_frame,width=300,height=320,corner_radius=15,
                                       fg_color=self.colors["card"],border_width=1,border_color=self.colors["border"])
        self.hero_frame.pack(pady=10,padx=20,anchor="center")
        self.hero_frame.pack_propagate(False)

        self.hero_heading = ctk.CTkLabel(self.hero_frame,text="Your thoughts,\n organised.",
                                         font=self.fonts["hero_title"],text_color=self.colors["accent"])
        self.hero_heading.pack(anchor="center",padx=20,pady=(25,8))

        self.hero_sub_heading = ctk.CTkLabel(self.hero_frame,text="Capture your ideas and keep your thoughts in one place.",
                                             font=self.fonts["body"],text_color=self.colors["muted"],
                                             wraplength=250,justify="left")
        self.hero_sub_heading.pack(padx=(30,20),pady=(5,8),anchor="w")

        self.hero_img = self.asset_loader.get("hero",size=(115,115))
        self.hero_img_label = ctk.CTkLabel(self.hero_frame,text="",image=self.hero_img,fg_color="transparent")
        self.hero_img_label.pack(pady=2)

        self.hero_button = ctk.CTkButton(self.hero_frame,font=self.fonts["button"],fg_color=self.colors["accent"],
                                         text_color=self.colors["on_accent"],hover_color=self.colors["accent_hover"],
                                         corner_radius=8,width=210,height=40,command=self.show_add_notes)
        self.hero_button.pack(pady=(8,15))

        notes = view_notes()

        if len(notes) > 0:
            self.hero_button.configure(text="Create A New Note →")
        else:
            self.hero_button.configure(text="Create Your First Note →")

    #Add Notes page
    def show_add_notes(self):
        self.set_active_page("Add Notes ➕")
        self.clear_main_frame()
        self.header_wave_method("Add A New Note","Give your ideas a place.\nWrite, save, and revisit your thoughts anytime.",pady=(28,18))

        self.add_notes_content_frame = ctk.CTkFrame(self.main_frame,fg_color="transparent",height=600)
        self.add_notes_content_frame.pack(expand=True,pady=(10,0))

        self.form_frame = ctk.CTkFrame(self.add_notes_content_frame,width=550,height=410,fg_color=self.colors["card"],corner_radius=15,
                                      border_width=1,border_color=self.colors["border"])
        self.form_frame.pack(padx=(25,0),pady=(30,0),side="left")
        self.form_frame.pack_propagate(False)

        self.illustration_frame = ctk.CTkFrame(self.add_notes_content_frame,fg_color="transparent",width=180,height=300)
        self.illustration_frame.pack(side="right",padx=(95,0))
        self.illustration_frame.pack_propagate(False)

        self.form_title = ctk.CTkLabel(self.form_frame,text="Note Title",font=self.fonts["section_title"],text_color=self.colors["text"])
        self.form_title.pack(pady=(22,8),padx=25,anchor="w")

        self.form_entry = ctk.CTkEntry(self.form_frame,width=500,height=40,font=self.fonts["input"],placeholder_text="Enter your note title...",
                                       corner_radius=8,fg_color=self.colors["input_bg"],border_color=self.colors["input_border"],text_color=self.colors["text"],
                                       placeholder_text_color=self.colors["muted"])
        self.form_entry.pack(padx=25,pady=5,anchor="w")

        self.note_content_title = ctk.CTkLabel(self.form_frame,text="Note Content",font=self.fonts["card_title"],text_color=self.colors["text"])
        self.note_content_title.pack(padx=25,pady=(18,8),anchor="w")

        self.note_textbox = ctk.CTkTextbox(self.form_frame,width=500,height=160,font=self.fonts["input"],border_width=1.5,corner_radius=8,
                                         fg_color=self.colors["input_bg"],border_color=self.colors["input_border"],text_color=self.colors["text"],
                                         scrollbar_button_color=self.colors["hover"],scrollbar_button_hover_color=self.colors["accent"])
        self.note_textbox.pack(padx=25,pady=5,anchor="w")

        self.save_note_button = ctk.CTkButton(self.form_frame,text="Save Note  ✓",width=180,height=37,font=self.fonts["button"],
                                            text_color=self.colors["on_accent"],fg_color=self.colors["accent"],hover_color=self.colors["accent_hover"],
                                            corner_radius=8,command=self.save_note)
        self.save_note_button.pack(pady=(10,0),anchor="center")
        self.save_note_button.pack_propagate(False)

        self.add_image = self.asset_loader.get("add",size=(160,160))
        self.add_image_label = ctk.CTkLabel(self.illustration_frame,text="",image=self.add_image,fg_color="transparent")
        self.add_image_label.pack(pady=(35,10))

        self.illustration_text = ctk.CTkLabel(self.illustration_frame,text="Your thoughts,\nyour space.",font=self.fonts["editorial"],
                                            text_color=self.colors["muted"],justify="center")
        self.illustration_text.pack(pady=5)

    def save_note(self):
        title = self.form_entry.get()
        content = self.note_textbox.get("1.0","end-1c")
        if not title.strip() or not content.strip():
            return
        new_note = f"Title: {title}\nContent:{content}"
        add_note(new_note)
        self.form_entry.delete(0,"end")
        self.note_textbox.delete("1.0","end")

    #View Notes page
    def show_notes(self):
        self.set_active_page("View Notes 📄")
        self.clear_main_frame()
        self.header_wave_method("Your Notes","All your saved thoughts, organised in one place.",pady=(18,12))

        self.view_content_container = ctk.CTkFrame(self.main_frame,fg_color="transparent")
        self.view_content_container.pack(fill="both",expand=True,padx=10,pady=(0,5))

        self.view_illustration_frame = ctk.CTkFrame(self.view_content_container,width=220,height=300,fg_color="transparent")
        self.view_illustration_frame.pack(pady=(45,0),padx=(0,40),side="right")
        self.view_illustration_frame.pack_propagate(False)

        self.view_img = self.asset_loader.get("view",size=(150,150))
        self.view_image = ctk.CTkLabel(self.view_illustration_frame,text="",image=self.view_img,fg_color="transparent")
        self.view_image.pack(pady=(35,10))

        self.view_text = ctk.CTkLabel(self.view_illustration_frame,text="Every note, one place.",font=self.fonts["editorial"],
                                      text_color=self.colors["muted"],justify="center")
        self.view_text.pack(pady=5)

        notes = view_notes()

        if len(notes) == 0:
            self.view_notes_frame = ctk.CTkFrame(self.view_content_container,width=650,height=500,fg_color=self.colors["main"])
            self.view_notes_frame.pack(padx=(30,0),pady=10,side="left",anchor="n")
            self.view_notes_frame.pack_propagate(False)

            self.empty_state_frame = ctk.CTkFrame(self.view_notes_frame,fg_color=self.colors["card"],corner_radius=28,height=200,width=480)
            self.empty_state_frame.pack(padx=(40,0),pady=(0,50),expand=True)
            self.empty_state_frame.pack_propagate(False)

            self.empty_heading = ctk.CTkLabel(self.empty_state_frame,text="No notes yet!",font=self.fonts["hero_title"],text_color=self.colors["text"])
            self.empty_heading.pack(pady=(45,12))

            self.empty_description = ctk.CTkLabel(self.empty_state_frame,text="Your thoughts deserve a place.\nCreate your first note!",
                                                font=self.fonts["editorial"],text_color=self.colors["muted"],justify="center")
            self.empty_description.pack(padx=20)

        else:
            self.view_notes_frame = ctk.CTkScrollableFrame(self.view_content_container,width=650,height=500,fg_color=self.colors["main"],
                scrollbar_fg_color=self.colors["main"],scrollbar_button_color=self.colors["border"],scrollbar_button_hover_color=self.colors["accent"])
            self.view_notes_frame.pack(padx=(30,0),pady=10,side="left",anchor="n")

            for note in notes:
                self._render_view_note_card(note,20,35)

    #Shared note-card renderer for static and scrollable View Notes layouts
    def _render_view_note_card(self,note,padx,height_pad):
        self.view_notes_content_frame = ctk.CTkFrame(self.view_notes_frame,width=520,corner_radius=12,
                                                    fg_color=self.colors["card"],border_width=1,border_color=self.colors["border"])
        self.view_notes_content_frame.pack(pady=10,anchor="center",padx=padx)

        lines = note.split("\n")
        timestamp_title = lines[0]
        timestamp,title = timestamp_title.split(" Title: ",1)
        content = "\n".join(lines[1:]).replace("Content:","").strip()

        self.note_title_label = ctk.CTkLabel(self.view_notes_content_frame,text=title,font=self.fonts["card_title"],text_color=self.colors["accent"])
        self.note_title_label.pack(padx=20,pady=(16,6),anchor="w")

        self.note_content_label = ctk.CTkLabel(self.view_notes_content_frame,text=content,font=self.fonts["body"],text_color=self.colors["text"],
                                             justify="left",wraplength=450,anchor="w",width=460)
        self.note_content_label.pack(padx=20,pady=5,anchor="w")

        self.note_time_label = ctk.CTkLabel(self.view_notes_content_frame,text=timestamp,font=self.fonts["meta"],text_color=self.colors["muted"])
        self.note_time_label.pack(padx=20,pady=(5,12),anchor="w")

        self.update_idletasks()
        self.note_content_label.update_idletasks()
        required_height = (
            self.note_title_label.winfo_height()
            + self.note_content_label.winfo_height()
            + self.note_time_label.winfo_height()
            + height_pad
        )
        self.view_notes_content_frame.configure(height=required_height)

    #Search Notes page
    def show_search_notes(self):
        self.set_active_page("Search Notes 🔍")
        self.clear_main_frame()
        self.header_wave_method("Search Notes","Find your notes whenever needed.",pady=(18,12))

        self.search_frame = ctk.CTkFrame(self.main_frame,fg_color="transparent",width=600,height=70,corner_radius=0)
        self.search_frame.pack(pady=(10,10),padx=(0,120))
        self.search_frame.pack_propagate(False)

        self.search_bar_frame = ctk.CTkFrame(self.search_frame,width=420,height=50,fg_color=self.colors["card"],corner_radius=15,
                                            border_width=1,border_color=self.colors["border"])
        self.search_bar_frame.pack(padx=(0,50),pady=(10,5),side="left")
        self.search_bar_frame.pack_propagate(False)

        self.suggestion_frame = ctk.CTkFrame(self.main_frame,width=440,height=0,fg_color=self.colors["secondary_card"],corner_radius=10)
        self.main_frame.update_idletasks()

        self.search_content_container = ctk.CTkFrame(self.main_frame,width=900,height=520,fg_color="transparent")
        self.search_content_container.pack(padx=10,pady=(0,5),anchor="center")

        self.results_frame = ctk.CTkFrame(self.search_content_container,width=600,height=510,fg_color="transparent")
        self.results_frame.pack(padx=20,pady=(0,5),side="left",anchor="n")
        self.results_frame.pack_propagate(False)

        self.results_heading_frame = ctk.CTkFrame(self.results_frame,width=550,height=125,fg_color="transparent",corner_radius=0)
        self.results_heading_frame.pack(pady=(5,0),padx=10,anchor="center")
        self.results_heading_frame.pack_propagate(False)

        self.search_illustration_frame = ctk.CTkFrame(self.search_content_container,width=220,height=200,fg_color="transparent")
        self.search_illustration_frame.pack(padx=(20,0),pady=10,side="right")

        self.icon_search = self.asset_loader.get("search_icon",size=(22,22))
        self.search_icon = ctk.CTkLabel(self.search_bar_frame,text="",image=self.icon_search,fg_color="transparent")
        self.search_icon.pack(side="left",padx=(15,5))

        self.search_entry = ctk.CTkEntry(self.search_bar_frame,width=360,height=40,fg_color="transparent",font=self.fonts["input"],
                                         text_color=self.colors["text"],placeholder_text=" Enter a keyword to search your notes...",
                                         placeholder_text_color=self.colors["muted"],border_width=0,corner_radius=0)
        self.search_entry.pack(side="left",padx=(0,10))

        self.search_button = ctk.CTkButton(self.search_frame,text="Search",font=self.fonts["button"],fg_color=self.colors["accent"],
                                        text_color=self.colors["on_accent"],hover_color=self.colors["accent_hover"],width=100,height=40,
                                        corner_radius=12,command=self.search_notes)
        self.search_button.pack(padx=10,side="left",pady=2)

        self.search_entry.bind("<Return>",self.navigate_suggestions)
        self.search_entry.bind("<KeyRelease>",self.show_suggestions)
        self.search_entry.bind("<KeyPress>",self.reset_search_flag)

        self.results_heading = ctk.CTkLabel(self.results_heading_frame,text="Search Results",font=self.fonts["hero_title"],text_color=self.colors["text"])
        self.results_heading.pack(pady=(10,5))

        self.results_subheading = ctk.CTkLabel(self.results_heading_frame,text="Search for your notes\nEnter a keyword above to find your saved notes.",
                                             text_color=self.colors["muted"],font=self.fonts["editorial"])
        self.results_subheading.pack(pady=5)

        self.search_img = self.asset_loader.get("search",size=(95,95))
        self.search_image = ctk.CTkLabel(self.search_illustration_frame,text="",image=self.search_img,width=140,fg_color="transparent")
        self.search_image.pack(pady=(0,10))

        self.search_text = ctk.CTkLabel(self.search_illustration_frame,text="Find your thoughts,\ninstantly.",font=self.fonts["editorial"],
                                        text_color=self.colors["muted"],justify="center")
        self.search_text.pack(padx=5)

        self.suggestion_buttons = []
        self.selected_suggestion = -1
        self.search_performed = False

        self.search_entry.bind("<Up>",self.navigate_suggestions)
        self.search_entry.bind("<Down>",self.navigate_suggestions)
        self.search_entry.bind("<Escape>",self.navigate_suggestions)

    def search_notes(self,event=None):
        self.search_performed = True

        if hasattr(self,"suggestion_frame"):
            self.suggestion_frame.place_forget()

        self.suggestion_buttons = []
        self.selected_suggestion = -1

        keyword = self.search_entry.get().strip()

        if hasattr(self,"results_display_frame"):
            self.results_display_frame.destroy()

        if not keyword:
            self.results_display_frame = ctk.CTkFrame(self.results_frame,width=550,fg_color=self.colors["card"],
                                                      corner_radius=12,border_width=1,border_color=self.colors["border"])
            self.results_display_frame.pack(pady=(0,10),padx=(30,0),anchor="center")

            self.no_search_label = ctk.CTkLabel(self.results_display_frame,text="Enter a keyword to search your notes.",
                                                text_color=self.colors["muted"],font=self.fonts["editorial"],width=500)
            self.no_search_label.pack(pady=30)
            return

        searched_notes = search_note(keyword)
        use_scrollbar = len(searched_notes) > 1

        if len(searched_notes) == 1:
            note = searched_notes[0]
            timestamp_title = note.split("\n",1)[0]
            note_title = timestamp_title.split("Title:",1)[-1].strip()
            content = note.split("\n",1)[1] if "\n" in note else ""
            content = content.replace("Content:","",1).strip()
            timestamp = timestamp_title.split("Title:",1)[0].strip()

            temp_frame = ctk.CTkFrame(self.results_frame,width=500,fg_color="transparent")
            temp_frame.pack()

            temp_title = ctk.CTkLabel(temp_frame,text=note_title,font=self.fonts["card_title"],wraplength=470)
            temp_title.pack(pady=(15,6),padx=15)

            temp_content = ctk.CTkLabel(temp_frame,text=content,font=self.fonts["body"],wraplength=470)
            temp_content.pack(pady=5,padx=15)

            temp_timestamp = ctk.CTkLabel(temp_frame,text=timestamp,font=self.fonts["meta"],wraplength=470)
            temp_timestamp.pack(pady=(8,15),padx=15)

            self.update_idletasks()
            required_height = temp_frame.winfo_reqheight()
            temp_frame.destroy()

            if required_height > 330:
                use_scrollbar = True

        if use_scrollbar:
            self.results_display_frame = ctk.CTkScrollableFrame(self.results_frame,width=550,height=365,
                fg_color=self.colors["card"],corner_radius=12,border_width=1,border_color=self.colors["border"],
                scrollbar_fg_color=self.colors["card"],scrollbar_button_color=self.colors["border"],
                scrollbar_button_hover_color=self.colors["accent"])
        else:
            self.results_display_frame = ctk.CTkFrame(self.results_frame,width=550,fg_color=self.colors["card"],
                                                      corner_radius=12,border_width=1,border_color=self.colors["border"])

        self.results_display_frame.pack(pady=(0,10),padx=(30,0),anchor="center")

        if not searched_notes:
            self.no_search_label = ctk.CTkLabel(self.results_display_frame,text="No matching notes found.",
                                                text_color=self.colors["muted"],font=self.fonts["editorial"],
                                                fg_color=self.colors["card"],width=500)
            self.no_search_label.pack(pady=30)
            return

        for note in searched_notes:
            timestamp_title = note.split("\n",1)[0]
            timestamp,note_title = timestamp_title.split("Title:",1) if "Title:" in timestamp_title else ("","Untitled Note")
            content = note.split("\n",1)[1] if "\n" in note else ""
            content = content.replace("Content:","",1).strip()

            self.searched_note_frame = ctk.CTkFrame(self.results_display_frame,width=500,corner_radius=12,
                                                      fg_color=self.colors["secondary_card"],border_width=1,border_color=self.colors["border"])
            self.searched_note_frame.pack(fill="x",padx=12,pady=10)

            self.note_title = ctk.CTkLabel(self.searched_note_frame,text=note_title.strip(),font=self.fonts["card_title"],
                                           text_color=self.colors["accent"],anchor="w",justify="left",wraplength=470)
            self.note_title.pack(pady=(15,6),padx=15,anchor="w")

            self.note_content = ctk.CTkLabel(self.searched_note_frame,text=content,font=self.fonts["body"],
                                             text_color=self.colors["text"],anchor="w",justify="left",wraplength=470)
            self.note_content.pack(pady=5,padx=15,anchor="w")

            self.note_timestamp = ctk.CTkLabel(self.searched_note_frame,text=timestamp.strip(),font=self.fonts["meta"],
                                               text_color=self.colors["muted"],anchor="e",justify="right",wraplength=470)
            self.note_timestamp.pack(pady=(8,15),padx=15,anchor="e")

        self.update_idletasks()

    def reset_search_flag(self,event=None):
        self.search_performed = False

    def show_suggestions(self,event=None):
        if getattr(self,"search_performed",False):
            return

        if event and event.keysym in ("Up","Down","Return","Escape"):
            return

        keyword = self.search_entry.get().strip().lower()
        if not keyword:
            if hasattr(self,"suggestion_frame"):
                self.suggestion_frame.place_forget()

            self.suggestion_buttons = []
            self.selected_suggestion = -1
            return

        all_notes = view_notes()
        suggestions = []

        for note in all_notes:
            first_line = note.split("\n")[0]

            if " Title: " in first_line:
                title = first_line.split(" Title: ",1)[1]

                if title.lower().startswith(keyword):
                    suggestions.append(title)

        if self.suggestion_frame.winfo_exists():
            self.suggestion_frame.destroy()

        if len(suggestions) <= 4:
            self.suggestion_frame = ctk.CTkFrame(self.main_frame,width=550,height=(len(suggestions)*39),
                                                 fg_color=self.colors["secondary_card"],corner_radius=15)
        else:
            self.suggestion_frame = ctk.CTkScrollableFrame(self.main_frame,width=550,height=156,fg_color=self.colors["secondary_card"],
                corner_radius=15,scrollbar_fg_color=self.colors["card"],scrollbar_button_color=self.colors["border"],
                scrollbar_button_hover_color=self.colors["accent"])

        self.suggestion_buttons = []
        self.selected_suggestion = -1

        for title in suggestions:
            self.suggestion_button = ctk.CTkButton(self.suggestion_frame,text=title,anchor="w",fg_color="transparent",corner_radius=5,
                                                  text_color=self.colors["text"],hover_color=self.colors["border"],height=35,
                                                  font=self.fonts["body"],command=lambda t=title:self.select_suggestion(t),
                                                  border_spacing=10,bg_color="transparent",width=350)
            self.suggestion_button.pack(fill="x",pady=2,padx=5,expand=True)
            self.suggestion_buttons.append(self.suggestion_button)

        if not suggestions:
            self.suggestion_frame.place_forget()
            return

        scaling = self.main_frame._get_widget_scaling()
        width = self.search_entry.winfo_width() / scaling
        self.suggestion_frame.configure(width=width+20,corner_radius=3)
        y = (self.search_bar_frame.winfo_rooty() - self.main_frame.winfo_rooty() + self.search_bar_frame.winfo_height()) / scaling
        x = (self.search_bar_frame.winfo_rootx() - self.main_frame.winfo_rootx()) / scaling
        self.suggestion_frame.place(x=x+20,y=y-2,anchor="nw")
        self.suggestion_frame.tkraise()

    #Select a suggestion and use the same results renderer as the Search button
    def select_suggestion(self,title):
        self.search_entry.delete(0,"end")
        self.search_entry.insert(0,title)
        self.search_notes()

    #Handle Up/Down/Escape/Return keyboard navigation inside suggestions
    def navigate_suggestions(self,event):
        if event.keysym == "Return":
            if self.suggestion_buttons and self.selected_suggestion != -1:
                selected_button = self.suggestion_buttons[self.selected_suggestion]
                title = selected_button.cget("text")

                self.search_entry.delete(0,"end")
                self.search_entry.insert(0,title)

            self.search_notes()
            return "break"

        if not self.suggestion_buttons:
            return "break"

        if event.keysym == "Down":
            self.selected_suggestion = (self.selected_suggestion + 1) % len(self.suggestion_buttons)

        elif event.keysym == "Up":
            self.selected_suggestion = (self.selected_suggestion - 1) % len(self.suggestion_buttons)

        elif event.keysym == "Escape":
            self.suggestion_frame.place_forget()
            self.selected_suggestion = -1
            self.suggestion_buttons = []
            return "break"

        for index,button in enumerate(self.suggestion_buttons):
            if index == self.selected_suggestion:
                button.configure(
                    fg_color=self.colors["accent_hover"],
                    border_color=self.colors["accent"],
                    border_width=2
                )
            else:
                button.configure(
                    fg_color=self.colors["secondary_card"],
                    border_width=0
                )

        return "break"

    #Delete Notes page
    def show_delete_notes(self):
        self.set_active_page("Delete Notes 🗑️")
        self.clear_main_frame()
        self.header_wave_method("Delete Notes","Remove notes you no longer need.",pady=(28,18))

        self.delete_notes_container = ctk.CTkFrame(self.main_frame,width=890,height=470,fg_color="transparent")
        self.delete_notes_container.pack(padx=(30,0),pady=(0,20),anchor="center")
        all_notes = view_notes()

        if len(all_notes) == 0:
            self.notes_card_frame = ctk.CTkFrame(self.delete_notes_container,width=570,height=470,fg_color="transparent")
            self.notes_card_frame.pack(side="left",padx=(0,10),pady=10,anchor="n")
            self.notes_card_frame.pack_propagate(False)
        else:
            self.notes_card_frame = ctk.CTkScrollableFrame(self.delete_notes_container,width=570,height=470,fg_color=self.colors["main"],
                scrollbar_fg_color=self.colors["main"],scrollbar_button_color=self.colors["border"],scrollbar_button_hover_color=self.colors["accent"])
            self.notes_card_frame.pack(side="left",padx=(0,10),pady=10,anchor="n")

        self.delete_illustration = ctk.CTkFrame(self.delete_notes_container,width=250,height=470,fg_color="transparent")
        self.delete_illustration.pack(side="right",padx=(50,10),pady=10,anchor="n")

        if not all_notes:
            self.no_notes_frame = ctk.CTkFrame(self.notes_card_frame,fg_color=self.colors["card"],corner_radius=28,height=200,width=480)
            self.no_notes_frame.pack(padx=(40,0),pady=(0,50),expand=True)
            self.no_notes_frame.pack_propagate(False)

            self.no_notes_title = ctk.CTkLabel(self.no_notes_frame,text="Nothing to delete!",font=self.fonts["hero_title"],text_color=self.colors["text"])
            self.no_notes_title.pack(pady=(45,12))

            self.no_notes_description = ctk.CTkLabel(self.no_notes_frame,text="Your saved notes will appear here when you create them.",
                                                   font=self.fonts["editorial"],text_color=self.colors["muted"],justify="center")
            self.no_notes_description.pack(padx=20)
        else:
            for notes in all_notes:
                first_line = notes.split("\n",1)[0]
                title = first_line.split("Title:",1)[1].strip()
                timestamp = first_line.split("Title:",1)[0].strip()
                content_list = notes.split("\n")[1:]
                content = "\n".join(content_list).replace("Content:","",1).strip()

                self.note_card = ctk.CTkFrame(self.notes_card_frame,width=550,fg_color=self.colors["card"],corner_radius=12,
                                              border_width=1,border_color=self.colors["border"])
                self.note_card.pack(fill="x",padx=10,pady=8)

                self.note_card_title = ctk.CTkLabel(self.note_card,text=title,font=self.fonts["card_title"],text_color=self.colors["accent"])
                self.note_card_title.pack(padx=20,pady=(15,5),anchor="w")

                self.note_card_content = ctk.CTkLabel(self.note_card,text=content,font=self.fonts["body"],text_color=self.colors["text"],
                                                    justify="left",wraplength=480)
                self.note_card_content.pack(padx=20,pady=5,anchor="w")

                self.button_frame = ctk.CTkFrame(self.note_card,fg_color="transparent")
                self.button_frame.pack(fill="x",padx=10,pady=(0,8))

                self.note_card_timestamp = ctk.CTkLabel(self.button_frame,text=timestamp,font=self.fonts["meta"],text_color=self.colors["muted"])
                self.note_card_timestamp.pack(padx=10,pady=5,anchor="w",side="left")

                self.delete_note_button = ctk.CTkButton(self.button_frame,text="Delete",width=90,height=32,fg_color="#F5215D",
                                                        font=self.fonts["button"],hover_color="#F7819A",text_color=self.colors["on_accent"],
                                                        corner_radius=8,command=lambda n=notes:self.delete_selected_note(n))
                self.delete_note_button.pack(padx=20,pady=5,anchor="e",side="right")

        self.delete_image = self.asset_loader.get("delete",size=(150,150))
        self.delete_image_label = ctk.CTkLabel(self.delete_illustration,text="",image=self.delete_image,fg_color="transparent")
        self.delete_image_label.pack(pady=(35,10))

        self.delete_illustration_text = ctk.CTkLabel(self.delete_illustration,text="Keep what matters.",font=self.fonts["editorial"],
                                                     text_color=self.colors["muted"],justify="center")
        self.delete_illustration_text.pack(pady=5)

    def delete_selected_note(self,note):
        confirm = messagebox.askyesno(title="Confirm Deletion",message="Are you sure you want to delete this note?",icon="warning")
        if confirm is True:
            result = delete_note(note)
            if not result:
                messagebox.showerror("Deletion Failed","Could not delete the note. Please try again.",icon="error")
            else:
                self.show_delete_notes()

    #Clear Notes page
    def show_clear_notes(self):
        self.set_active_page("Clear All Notes 🧹")
        self.clear_main_frame()
        self.header_wave_method("Clear Notes","Manage your saved notes and clear them when needed.",pady=(28,18))

        self.clear_content_container = ctk.CTkFrame(self.main_frame,width=870,height=470,fg_color="transparent")
        self.clear_content_container.pack(padx=10,pady=(50,0),anchor="center")
        self.clear_content_container.pack_propagate(False)

        self.clear_warning_frame = ctk.CTkFrame(self.clear_content_container,width=570,height=300,fg_color=self.colors["card"],
                                                corner_radius=15,border_width=1,border_color=self.colors["border"])
        self.clear_warning_frame.pack(side="left",padx=(20,10),pady=10,anchor="n")
        self.clear_warning_frame.pack_propagate(False)

        self.icon_label = ctk.CTkLabel(self.clear_warning_frame,text="⚠️",font=("Segoe UI",38),fg_color="transparent",text_color="yellow")
        self.icon_label.pack(pady=(25,5),anchor="center")

        self.warning_label = ctk.CTkLabel(self.clear_warning_frame,text="Clear All Notes?",font=self.fonts["hero_title"],
                                          fg_color="transparent",text_color="#FB1153")
        self.warning_label.pack(pady=5)

        self.warning_description = ctk.CTkLabel(self.clear_warning_frame,text="This action will permanently delete all your saved notes.\nThis cannot be undone.",
                                                font=self.fonts["body"],text_color=self.colors["muted"],fg_color="transparent",justify="center",wraplength=420)
        self.warning_description.pack(pady=(8,15))

        self.confirm_button = ctk.CTkButton(self.clear_warning_frame,text="Clear All Notes 🗑️",width=220,height=42,font=self.fonts["button"],
                                            fg_color=self.colors["text"],hover_color="#E06C85",text_color=self.colors["on_accent"],corner_radius=10,
                                            command=self.confirm_clear_notes)
        self.confirm_button.pack(pady=(5,20))

        self.clear_illustration = ctk.CTkFrame(self.clear_content_container,width=220,height=470,fg_color="transparent")
        self.clear_illustration.pack(side="right",padx=(20,30),pady=10,anchor="n")

        self.clear_image = self.asset_loader.get("clear",size=(150,150))
        self.clear_image_label = ctk.CTkLabel(self.clear_illustration,text="",image=self.clear_image,fg_color="transparent")
        self.clear_image_label.pack(pady=(35,10))

        self.clear_illustration_text = ctk.CTkLabel(self.clear_illustration,text="A fresh start, anytime.",font=self.fonts["editorial"],
                                                   text_color=self.colors["muted"],justify="center")
        self.clear_illustration_text.pack(pady=5)

    #Modal confirmation dialog with a 5-second safety delay before clearing all notes
    def confirm_clear_notes(self):
        self.confirm_window = ctk.CTkToplevel(self)
        self.confirm_window.title("Confirm Clear All")
        self.confirm_window.geometry("450x280")
        self.confirm_window.resizable(False,False)
        self.confirm_window.configure(fg_color=self.colors["app_bg"])
        self.confirm_window.attributes("-topmost",True)
        self.confirm_window.transient(self)
        self.confirm_window.iconbitmap("notepad-icon.ico")
        self.confirm_window.protocol("WM_DELETE_WINDOW",self.cancel_confirmation)

        self.confirm_frame = ctk.CTkFrame(self.confirm_window,width=400,height=230,fg_color=self.colors["main"],
                                          corner_radius=15,border_width=1,border_color=self.colors["border"])
        self.confirm_frame.pack(padx=15,pady=20,anchor="center")
        self.confirm_frame.pack_propagate(False)

        notes = view_notes()
        if not notes:
            self.confirm_icon = ctk.CTkLabel(self.confirm_frame,text="📝",font=("Segoe UI",32),fg_color="transparent",text_color=self.colors["muted"])
            self.confirm_icon.pack(anchor="center",pady=15)

            self.heading_label = ctk.CTkLabel(self.confirm_frame,text="Nothing to Clear!",font=self.fonts["section_title"],
                                              text_color=self.colors["accent"],fg_color="transparent",justify="center",wraplength=350)
            self.heading_label.pack(pady=10,anchor="center")

            self.description_label = ctk.CTkLabel(self.confirm_frame,text="You don't have any saved notes yet. Once you create some notes, you can clear them all from here",
                                                 font=self.fonts["body"],text_color=self.colors["muted"],fg_color="transparent",wraplength=350)
            self.description_label.pack(anchor="center",pady=8)

            self.button_frame = ctk.CTkFrame(self.confirm_frame,fg_color="transparent")
            self.button_frame.pack(pady=10)

            self.add_notes_button = ctk.CTkButton(self.button_frame,text="Add A Note",width=130,height=38,fg_color=self.colors["accent_hover"],
                                                 hover_color=self.colors["border"],text_color=self.colors["text"],font=self.fonts["button"],
                                                 corner_radius=8,state="normal",command=self.add_note)
            self.add_notes_button.pack(side="left",padx=10)

            self.return_button = ctk.CTkButton(self.button_frame,text="Return",width=130,height=38,fg_color=self.colors["border"],
                                              hover_color=self.colors["hover"],text_color=self.colors["text"],
                                              text_color_disabled=self.colors["text"],font=self.fonts["button"],
                                              corner_radius=8,command=self.cancel_confirmation)
            self.return_button.pack(side="left",padx=10)
        else:
            self.confirm_icon = ctk.CTkLabel(self.confirm_frame,text="⚠️",font=("Segoe UI",32),fg_color="transparent",text_color="yellow")
            self.confirm_icon.pack(anchor="center",pady=15)

            self.confirm_label = ctk.CTkLabel(self.confirm_frame,text="Are you sure you want to clear all notes?",font=self.fonts["section_title"],
                                              text_color=self.colors["text"],fg_color="transparent",justify="center",wraplength=350)
            self.confirm_label.pack(pady=10,anchor="center")

            self.countdown_label = ctk.CTkLabel(self.confirm_frame,text="Please wait 5 seconds...",font=self.fonts["editorial"],
                                                text_color="#F9E2AF",fg_color="transparent")
            self.countdown_label.pack(anchor="center",pady=8)

            self.button_frame = ctk.CTkFrame(self.confirm_frame,fg_color="transparent")
            self.button_frame.pack(pady=10)

            self.confirm_button = ctk.CTkButton(self.button_frame,text="Confirm🗑️",width=130,height=38,fg_color="#FB1153",
                                                 hover_color="#E06C85",text_color=self.colors["on_accent"],text_color_disabled=self.colors["on_accent"],
                                                 font=self.fonts["button"],corner_radius=8,state="disabled",command=self.clear_all_notes)
            self.confirm_button.pack(side="left",padx=10)

            self.cancel_button = ctk.CTkButton(self.button_frame,text="Cancel",width=130,height=38,fg_color=self.colors["border"],
                                              hover_color=self.colors["hover"],text_color=self.colors["text"],text_color_disabled=self.colors["text"],
                                              font=self.fonts["button"],corner_radius=8,command=self.cancel_confirmation)
            self.cancel_button.pack(side="left",padx=10)

            self.countdown = 5
            self.update_countdown()

        self.confirm_window.grab_set()

    def update_countdown(self):
        if self.countdown > 0:
            self.countdown_label.configure(text=f"Please wait {self.countdown} seconds...")
            self.countdown -= 1
            self.countdown_job = self.after(1000,self.update_countdown)
        else:
            self.countdown_label.configure(text="You can now confirm deletion.")
            self.confirm_button.configure(state="normal")

    def clear_all_notes(self):
        clear_notes()
        self.confirm_window.destroy()
        self.show_clear_notes()
        messagebox.showinfo("Success","All notes have been cleared successfully!",icon="info")

    def cancel_confirmation(self):
        if hasattr(self,"countdown_job"):
            self.after_cancel(self.countdown_job)
        self.confirm_window.destroy()

    def add_note(self):
        self.show_add_notes()
        self.cancel_confirmation()


app = NotesApp()
app.mainloop()
