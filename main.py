import tkinter as tk
from healthcare.gui import Dashboard

if __name__ == '__main__':
    root = tk.Tk()
    dashboard = Dashboard(root)
    root.after(200, dashboard.autoload)  # after the window is drawn, so any warning dialog appears over it
    root.mainloop()
