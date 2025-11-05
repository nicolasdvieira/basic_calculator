
import tkinter as tk
from tkinter import ttk, messagebox
import math


class Calculator:
    
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x550")
        self.root.resizable(False, False)
        
        # Configure color theme
        self.bg_color = "#1e1e1e"
        self.display_color = "#2d2d2d"
        self.button_color = "#3d3d3d"
        self.button_hover_color = "#4d4d4d"
        self.operator_color = "#ff9500"
        self.equals_color = "#0a84ff"
        self.text_color = "#ffffff"
        
        self.root.configure(bg=self.bg_color)
        
        # Calculator variables
        self.current_expression = ""
        self.current_result = "0"
        self.last_was_operator = False
        self.last_was_equals = False
        
        # Create interface
        self.create_display()
        self.create_buttons()
        
        # Bind keyboard keys
        self.bind_keys()
    
    def create_display(self):
        """Creates the calculator display"""
        # Display frame
        display_frame = tk.Frame(self.root, bg=self.bg_color)
        display_frame.pack(pady=20, padx=20, fill="x")
        
        # Expression display (smaller, on top)
        self.expression_label = tk.Label(
            display_frame,
            text="",
            font=("Arial", 14),
            bg=self.display_color,
            fg="#888888",
            anchor="e",
            padx=10,
            pady=5
        )
        self.expression_label.pack(fill="x")
        
        # Result display (larger, below)
        self.result_label = tk.Label(
            display_frame,
            text="0",
            font=("Arial", 32, "bold"),
            bg=self.display_color,
            fg=self.text_color,
            anchor="e",
            padx=10,
            pady=10
        )
        self.result_label.pack(fill="x")
    
    def create_buttons(self):
        """Creates all calculator buttons"""
        # Button frame
        button_frame = tk.Frame(self.root, bg=self.bg_color)
        button_frame.pack(pady=10, padx=20)
        
        # Button layout
        buttons = [
            ['C', 'DEL', '%', '/'],
            ['7', '8', '9', 'x'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['+/-', '0', '.', '=']
        ]
        
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                self.create_button(button_frame, text, i, j)
    
    def create_button(self, frame, text, row, column):
        """Creates an individual button"""
        # Define button color
        if text in ['/', 'x', '-', '+']:
            color = self.operator_color
        elif text == '=':
            color = self.equals_color
        elif text in ['C', 'DEL', '%', '+/-']:
            color = "#505050"
        else:
            color = self.button_color
        
        # Create button
        button = tk.Button(
            frame,
            text=text,
            font=("Arial", 18, "bold"),
            bg=color,
            fg=self.text_color,
            activebackground=self.button_hover_color,
            activeforeground=self.text_color,
            border=0,
            cursor="hand2",
            width=5,
            height=2,
            command=lambda t=text: self.on_button_click(t)
        )
        
        # Position button
        if text == '0':
            button.grid(row=row, column=column, columnspan=1, 
                      padx=2, pady=2, sticky="nsew")
        else:
            button.grid(row=row, column=column, padx=2, pady=2, sticky="nsew")
        
        # Configure grid
        frame.grid_rowconfigure(row, weight=1)
        frame.grid_columnconfigure(column, weight=1)
        
        # Hover effect
        button.bind("<Enter>", lambda e, b=button, c=color: 
                  b.configure(bg=self.adjust_color(c, 1.2)))
        button.bind("<Leave>", lambda e, b=button, c=color: 
                  b.configure(bg=c))
    
    def adjust_color(self, hex_color, factor):
        """Adjusts the brightness of a hexadecimal color"""
        hex_color = hex_color.lstrip('#')
        rgb = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
        adjusted_rgb = tuple(min(255, int(c * factor)) for c in rgb)
        return '#{:02x}{:02x}{:02x}'.format(*adjusted_rgb)
    
    def on_button_click(self, text):
        """Processes button click"""
        if text == 'C':
            self.clear()
        elif text == 'DEL':
            self.delete()
        elif text == '=':
            self.calculate()
        elif text == '+/-':
            self.invert_sign()
        elif text == '%':
            self.calculate_percentage()
        elif text in ['/', 'x', '-', '+']:
            self.add_operator(text)
        else:
            self.add_number(text)
    
    def add_number(self, number):
        """Adds a number or decimal point"""
        if self.last_was_equals:
            self.clear()
            self.last_was_equals = False
        
        if number == '.' and '.' in self.current_result.split()[-1]:
            return
        
        if self.current_result == "0" and number != '.':
            self.current_result = number
        elif self.last_was_operator:
            self.current_result += " " + number
            self.last_was_operator = False
        else:
            self.current_result += number
        
        self.update_display()
    
    def add_operator(self, operator):
        """Adds a mathematical operator"""
        if self.last_was_equals:
            self.current_expression = self.current_result
            self.last_was_equals = False
        
        if not self.last_was_operator and self.current_result:
            if self.current_expression:
                self.calculate()
            self.current_expression = self.current_result
        
        # Convert symbols for display
        display_symbol = operator
        self.current_result += " " + display_symbol
        self.last_was_operator = True
        self.update_display()
    
    def calculate(self):
        """Calculates the result of the expression"""
        try:
            expression = self.current_result
            
            # Replace symbols for calculation
            expression = expression.replace('x', '*')
            expression = expression.replace('/', '/')
            expression = expression.replace(',', '.')
            
            # Calculate result
            result = eval(expression)
            
            # Format result
            if isinstance(result, float):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 10)
            
            self.current_expression = self.current_result
            self.current_result = str(result)
            self.last_was_equals = True
            self.last_was_operator = False
            
        except ZeroDivisionError:
            messagebox.showerror("Error", "Division by zero is not allowed!")
            self.clear()
        except Exception as e:
            messagebox.showerror("Error", f"Invalid expression!\n{str(e)}")
            self.clear()
        
        self.update_display()
    
    def clear(self):
        """Clears the display"""
        self.current_result = "0"
        self.current_expression = ""
        self.last_was_operator = False
        self.last_was_equals = False
        self.update_display()
    
    def delete(self):
        """Deletes the last character"""
        if self.last_was_equals:
            self.clear()
            return
        
        if len(self.current_result) > 1:
            if self.current_result[-1] == ' ':
                self.current_result = self.current_result[:-3]
                self.last_was_operator = False
            else:
                self.current_result = self.current_result[:-1]
        else:
            self.current_result = "0"
        
        self.update_display()
    
    def invert_sign(self):
        """Inverts the sign of the current number"""
        try:
            parts = self.current_result.split()
            last_number = parts[-1]
            number = float(last_number)
            number = -number
            
            if number.is_integer():
                number = int(number)
            
            parts[-1] = str(number)
            self.current_result = " ".join(parts)
            self.update_display()
        except:
            pass
    
    def calculate_percentage(self):
        """Calculates percentage"""
        try:
            parts = self.current_result.split()
            if len(parts) >= 1:
                last_number = float(parts[-1])
                result = last_number / 100
                
                if result.is_integer():
                    result = int(result)
                
                parts[-1] = str(result)
                self.current_result = " ".join(parts)
                self.update_display()
        except:
            pass
    
    def update_display(self):
        """Updates the display with current values"""
        self.expression_label.config(text=self.current_expression)
        self.result_label.config(text=self.current_result)
    
    def bind_keys(self):
        """Binds keyboard keys to buttons"""
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('<Escape>', lambda e: self.clear())
        self.root.bind('<BackSpace>', lambda e: self.delete())
        
        # Numbers and operators
        for i in range(10):
            self.root.bind(str(i), lambda e, n=str(i): self.add_number(n))
        
        self.root.bind('+', lambda e: self.add_operator('+'))
        self.root.bind('-', lambda e: self.add_operator('-'))
        self.root.bind('*', lambda e: self.add_operator('x'))
        self.root.bind('/', lambda e: self.add_operator('/'))
        self.root.bind('.', lambda e: self.add_number('.'))
        self.root.bind('%', lambda e: self.calculate_percentage())


def main():
    """Main function"""
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()