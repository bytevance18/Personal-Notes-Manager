# 📝 Personal Notes Manager

A desktop-based note-taking application built using **Python and CustomTkinter**. It provides a clean graphical interface to create, view, search, and manage personal notes with persistent local storage.

## ✨ Features

- **Home Dashboard** – View your total notes and recently added notes.
- **Add Notes** – Create notes with a title and content.
- **View Notes** – Browse all your saved notes.
- **Search Notes** – Find notes using keywords with autocomplete suggestions.
- **Delete Notes** – Delete individual notes.
- **Clear All Notes** – Remove all saved notes with a confirmation dialog.
- **Dark & Light Mode** – Switch between two visual themes.
- **Persistent Storage** – Notes are stored locally using Python file handling.
- **Custom UI** – Modern interface with custom colours, icons, and navigation.

## 🛠️ Technologies Used

- **Python** – Core programming language.
- **CustomTkinter** – Modern graphical user interface.
- **Tkinter** – GUI functionality and dialog boxes.
- **Pillow (PIL)** – Image processing and application icons.
- **File Handling** – Local storage and management of notes.

## 📂 Project Structure

```text
Personal-Notes-Manager/
│
├── main.py              # Main application and GUI
├── notes.py             # Note management and file handling
├── asset_loader.py      # Application asset management
├── notes.txt            # Local storage for notes
├── README.md            # Project documentation
└── Assets/              # Images and application assets
```

*Note: The Assets folder represents the location of your application's assets, if organised into a separate folder.*

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/bytevance18/Personal-Notes-Manager.git
```

### 2. Navigate to the project directory

```bash
cd Personal-Notes-Manager
```

### 3. Install dependencies

```bash
pip install customtkinter pillow
```

### 4. Run the application

```bash
python main.py
```

## 💾 Data Storage

The application uses Python file handling to store notes locally in `notes.txt`.

Your notes remain saved between application sessions.

## 🚀 Future Improvements

- Export notes to PDF or other formats.
- Add note-editing functionality.
- Implement categories and tags.
- Add additional customisation options.

## 👨‍💻 Author

**bytevance18**

GitHub: [@bytevance18](https://github.com/bytevance18)

---

⭐ If you find this project interesting, consider giving the repository a star!

## Star History

[![Star History Chart](https://api.star-history.com/chart?repos=bytevance18/personal-notes-manager&type=date&legend=top-left)](https://www.star-history.com/?repos=bytevance18%2Fpersonal-notes-manager&type=date&legend=top-left)
