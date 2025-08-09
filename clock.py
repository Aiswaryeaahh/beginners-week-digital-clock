from tkinter import *      # Import all Tkinter GUI functions
from time import strftime  # Import strftime to get current time as a string

# Create the main application window
root = Tk()
root.title('Digital Clock')  # Set window title

# Create the clock label (where time will be displayed)
lbl = Label(root,
            font=('calibri', 40, 'bold'),  # Font family, size, style
            background='blue',             # Background color
            foreground='white')            # Text color

# Function to update the time every second
def time():
    string = strftime('%H:%M:%S %p')  # Get current time in 12-hour format with AM/PM
    lbl.config(text=string)           # Update the label text
    lbl.after(1000, time)              # Call the time() function again after 1 second

# Place the label in the center of the window
lbl.pack(anchor='center')

# Start the clock updates
time()

# Run the Tkinter event loop (keeps the window open)
root.mainloop()
