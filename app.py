#Import modules
from tkinter import *
from tkinter import ttk, messagebox
# Import the new translator and its language list
from deep_translator import GoogleTranslator
from deep_translator.constants import GOOGLE_LANGUAGES_TO_CODES

# --- Language Data ---
# Create a map of {TitleCaseName: lowercase_name}
# e.g., {"English": "english"}
LANG_NAME_MAP = {name.title(): name for name in GOOGLE_LANGUAGES_TO_CODES.keys()}
# Create the sorted list of title-cased names
LANG_NAMES = sorted(LANG_NAME_MAP.keys())
SRC_LANG_NAMES = ["Auto-Detect"] + LANG_NAMES


# --- Core Functions ---

def do_translate():
    """
    Performs the translation based on user input.
    """
    try:
        # Get data from widgets
        input_text = Input_text.get(1.0, END).strip()
        src_lang_name = src_lang.get()
        dest_lang_name = dest_lang.get()

        # Check for empty input
        if not input_text:
            status_label.config(text="Please enter text to translate.")
            return

        # Check for valid language selection
        if dest_lang_name == 'Choose output language':
            status_label.config(text="Please choose an output language.")
            return
        
        # --- Convert language names to codes ---
        # Get the lowercase name (e.g., "English" -> "english")
        src_lang_key = 'auto' if src_lang_name == "Auto-Detect" else LANG_NAME_MAP[src_lang_name]
        dest_lang_key = LANG_NAME_MAP[dest_lang_name]

        # Get the code (e.g., "english" -> "en")
        src_code = 'auto' if src_lang_key == 'auto' else GOOGLE_LANGUAGES_TO_CODES[src_lang_key]
        dest_code = GOOGLE_LANGUAGES_TO_CODES[dest_lang_key]

        # --- API Call ---
        # Initialize the translator with source and target languages
        translator = GoogleTranslator(source=src_code, target=dest_code)
        # Translate the text
        translated_text = translator.translate(text=input_text)
        
        # --- Update UI ---
        Output_text.delete(1.0, END)
        Output_text.insert(END, translated_text)
        
        # --- Get Detected Language (if auto) ---
        detected_src_name = src_lang_name
        
        # THIS BLOCK IS THE FIX
        if src_lang_name == 'Auto-Detect':
            try:
                # Use the correct method to detect the language
                detected_code_list = GoogleTranslator().detect(text=input_text)
                detected_code = detected_code_list[0] # get the code (e.g., 'en')
                
                # Find the full name (e.g., 'English')
                for name, code in GOOGLE_LANGUAGES_TO_CODES.items():
                    if code == detected_code:
                        detected_src_name = name.title()
                        break
            except Exception as e:
                # If detection fails, just show "Auto-Detect"
                print(f"Language detection failed: {e}")
                detected_src_name = "Auto-Detect"
        
        # This will now run successfully
        status_label.config(text=f"Translated from {detected_src_name} to {dest_lang_name}.")

    except Exception as e:
        # This will now only catch REAL translation errors
        status_label.config(text=f"Error: {e}")
        messagebox.showerror("Translation Error", f"An error occurred during translation:\n{e}\n\n(Please check your internet connection)")

def swap_languages():
    """
    Swaps the source and destination languages and their text.
    """
    src_val = src_lang.get()
    dest_val = dest_lang.get()
    
    in_text = Input_text.get(1.0, END).strip()
    out_text = Output_text.get(1.0, END).strip()

    # Don't allow swapping "Auto-Detect" to the destination
    if src_val == "Auto-Detect":
        status_label.config(text="Cannot swap 'Auto-Detect' to destination.")
        return

    # Set new combobox values
    src_lang.set(dest_val)
    dest_lang.set(src_val)
    
    # Set new text values
    Input_text.delete(1.0, END)
    Input_text.insert(END, out_text)
    Output_text.delete(1.0, END)
    Output_text.insert(END, in_text)
    
    status_label.config(text="Languages and text swapped.")

def clear_all():
    """
    Clears both text boxes and the status label.
    """
    Input_text.delete(1.0, END)
    Output_text.delete(1.0, END)
    status_label.config(text="")
    src_lang.set('Auto-Detect')
    dest_lang.set('Choose output language')

def copy_to_clipboard():
    """
    Copies the text from the output box to the clipboard.
    """
    output_text = Output_text.get(1.0, END).strip()
    if output_text:
        root.clipboard_clear()
        root.clipboard_append(output_text)
        status_label.config(text="Copied to clipboard!")
    else:
        status_label.config(text="Nothing to copy.")


# --- Main Application Setup ---
root = Tk()
root.title("Sathyabama University :: Language Translator")
root.geometry('1200x550')  # Increased height for better spacing
root.resizable(True, True)

# Configure the main window's grid
root.columnconfigure(0, weight=1)  # Input column
root.columnconfigure(1, weight=0)  # Middle buttons column
root.columnconfigure(2, weight=1)  # Output column
root.rowconfigure(2, weight=1)  # Text boxes row

# --- Styles ---
style = ttk.Style()
style.theme_use('clam') # 'clam', 'alt', 'default', 'classic'

# Configure styles
style.configure('.', font=('Helvetica', 12))
style.configure('TFrame', background='ghost white')
style.configure('TLabel', background='ghost white')
style.configure('Title.TLabel', font=('Helvetica', 20, 'bold'), foreground='green')
style.configure('Header.TLabel', font=('Helvetica', 13, 'italic'), foreground='brown')
style.configure('Footer.TLabel', font=('Helvetica', 11), foreground='green')
style.configure('TButton', font=('Helvetica', 12), padding=5)
style.configure('Status.TLabel', font=('Helvetica', 10), background='white smoke')

# --- Main UI Widgets ---

# Row 0: Title
title_label = ttk.Label(root, text="LANGUAGE TRANSLATOR", style='Title.TLabel')
title_label.grid(row=0, column=0, columnspan=3, pady=(10, 15))

# Row 1: Language Selection
src_lang = ttk.Combobox(root, values=SRC_LANG_NAMES, width=25, font=('Helvetica', 11), state="readonly")
src_lang.grid(row=1, column=0, padx=10, pady=5, sticky='sw')
src_lang.set('Auto-Detect')

dest_lang = ttk.Combobox(root, values=LANG_NAMES, width=25, font=('Helvetica', 11), state="readonly")
dest_lang.grid(row=1, column=2, padx=10, pady=5, sticky='se')
dest_lang.set('Choose output language')

# Row 2: Text Boxes and Buttons
# Input Frame (Text + Scrollbar)
input_frame = ttk.Frame(root, relief=SOLID, borderwidth=1)
input_frame.grid(row=2, column=0, padx=10, pady=5, sticky='nsew')
input_frame.columnconfigure(0, weight=1)
input_frame.rowconfigure(0, weight=1)

Input_text = Text(input_frame, font='verdana 12', height=11, wrap=WORD, padx=5, pady=5, borderwidth=0, undo=True)
Input_text.grid(row=0, column=0, sticky='nsew')
input_scroll = ttk.Scrollbar(input_frame, orient=VERTICAL, command=Input_text.yview)
input_scroll.grid(row=0, column=1, sticky='ns')
Input_text.config(yscrollcommand=input_scroll.set)

# Middle Button Frame
middle_frame = ttk.Frame(root)
middle_frame.grid(row=2, column=1, padx=5, sticky='n')

trans_btn = ttk.Button(middle_frame, text='Translate', command=do_translate)
trans_btn.pack(pady=10, fill='x')

swap_btn = ttk.Button(middle_frame, text='↔', command=swap_languages)
swap_btn.pack(pady=10, fill='x')

clear_btn = ttk.Button(middle_frame, text='X', command=clear_all)
clear_btn.pack(pady=10, fill='x')

copy_btn = ttk.Button(middle_frame, text='Copy', command=copy_to_clipboard)
copy_btn.pack(pady=10, fill='x')


# Output Frame (Text + Scrollbar)
output_frame = ttk.Frame(root, relief=SOLID, borderwidth=1)
output_frame.grid(row=2, column=2, padx=10, pady=5, sticky='nsew')
output_frame.columnconfigure(0, weight=1)
output_frame.rowconfigure(0, weight=1)

Output_text = Text(output_frame, font='verdana 12', height=11, wrap=WORD, padx=5, pady=5, borderwidth=0, undo=True)
Output_text.grid(row=0, column=0, sticky='nsew')
output_scroll = ttk.Scrollbar(output_frame, orient=VERTICAL, command=Output_text.yview)
output_scroll.grid(row=0, column=1, sticky='ns')
Output_text.config(yscrollcommand=output_scroll.set)


# Row 3: Status Bar
status_label = ttk.Label(root, text="", style='Status.TLabel', anchor='w', relief=SUNKEN)
status_label.grid(row=3, column=0, columnspan=3, pady=(5, 0), sticky='ew')

# Row 4: Footer
footer_label = ttk.Label(root, text="© Sathyabama University (School of Computing)", style='Footer.TLabel', anchor='center')
footer_label.grid(row=4, column=0, columnspan=3, pady=(5, 10), sticky='ew')

# --- Run Application ---
root.mainloop()