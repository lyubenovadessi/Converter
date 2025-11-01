# 🔢 Unit Converter
A simple, dynamic, and beginner-friendly unit converter app built using Python’s Tkinter GUI toolkit.
The app allows users to choose between multiple conversion types (like Miles -> Kilometers or Minutes -> Milliseconds) and perform instant calculations with a clean graphical interface.

# 🧩 Features
  - Interactive and minimal user interface
  - Multiple conversion types available
  - Real-time calculation with input validation
  - Dynamic menu navigation (Back and Calculate buttons)
  - Easy to add more converters-just edit a single dictionary

# ⚙️ How It Works
The converter dynamically builds a form based on your selection from the main menu.
It reads from a central CONVERTERS dictionary, which defines:
  - The units
  - The conversion factor

# 🎨 GUI Preview
The app uses a simple grid layout inside a dynamic Frame, making it easy to update or extend.
  - Element	Description
  - Listbox	Displays all available converters
  - Entry	User input field
  - Label	Displays results and units
  - Button	Calculates or navigates back

# 💡 Future Improvements
  - Add two-way conversion (Km -> Miles, etc.)
  - Add more unit categories (temperature, weight, time, etc.)
  - Include dropdown menus instead of listbox
  - Save conversion history to a text file
