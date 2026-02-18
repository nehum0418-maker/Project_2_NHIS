import tkinter as tk
from tkinter import messagebox
import math

class SimpleCasioCalculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Casio Calculator")
        self.window.geometry("320x580")  # More compact size
        self.window.configure(bg="#2c3e50")
        
        self.current = ""
        self.result = ""
        
        self.setup_ui()
        

    def format_number(self, num):
        """Format number as int if whole number, otherwise as float"""
        if isinstance(num, (int, float)):
            if num == int(num):
                return str(int(num))
            else:
                return f"{num:.4f}"
        return str(num)

    def setup_ui(self):
        # Title - smaller
        title = tk.Label(self.window, text="CASIO", font=("Arial", 11, "bold"),
                        bg="#2c3e50", fg="white")
        title.pack(pady=5)
        
        # Display - smaller
        self.display = tk.Entry(self.window, font=("Arial", 16), 
                               justify="right", bd=5)
        self.display.pack(pady=5, padx=15, fill="x")
        self.display.insert(0, "0")
        
        # Buttons - more compact
        button_frame = tk.Frame(self.window, bg="#2c3e50")
        button_frame.pack(pady=5, fill="both", expand=True)
        
        # Button layout - better organized with all trig functions
        buttons = [
            ['7', '8', '9', '÷', 'AC'],
            ['4', '5', '6', '×', 'DEL'],
            ['1', '2', '3', '-', '√'],
            ['0', '.', '=', '+', 'x²'],
            ['sin()', 'cos()', 'tan()', '(', ')'],
            ['cosec()', 'sec()', 'cot()', 'log()', 'ln()'],
        ]
        
        for i, row in enumerate(buttons):
            for j, text in enumerate(row):
                if text == '':
                    continue
                    
                # Button colors
                if text == '=':
                    color = "#27ae60"
                elif text in ['+', '-', '×', '÷']:
                    color = "#e74c3c"
                elif text in ['sin()', 'cos()', 'tan()', 'cosec()', 'sec()', 'cot()', 'log()', 'ln()', '√', 'x²']:
                    color = "#3498db"
                elif text in ['AC', 'DEL']:
                    color = "#34495e"
                else:
                    color = "#7f8c8d"
                
                # Smaller font sizes
                font_size = 7 if text in ['sin()', 'cos()', 'tan()', 'cosec()', 'sec()', 'cot()', 'log()', 'ln()'] else 10
                
                # Smaller buttons
                btn = tk.Button(button_frame, text=text, width=4, height=1,
                              font=("Arial", font_size, "bold"), bg=color, fg="white",
                              command=lambda t=text: self.click(t))
                btn.grid(row=i, column=j, padx=1, pady=1, sticky="nsew")
        
        # Configure grid to expand properly
        for i in range(6):
            button_frame.grid_rowconfigure(i, weight=1)
        for j in range(5):
            button_frame.grid_columnconfigure(j, weight=1)
        
        # Single ALGEBRA button - smaller
        algebra_btn = tk.Button(self.window, text="ALGEBRA FORMULAS", 
                               font=("Arial", 10, "bold"), bg="#9b59b6", 
                               fg="white", pady=8, command=self.open_algebra)
        algebra_btn.pack(fill="x", padx=15, pady=5)
    
    def click(self, key):
        if key == 'AC':
            self.current = ""
            self.display.delete(0, tk.END)
            self.display.insert(0, "0")
            
        elif key == 'DEL':
            self.current = self.current[:-1]
            self.display.delete(0, tk.END)
            self.display.insert(0, self.current if self.current else "0")
            
        elif key == '=':
            try:
                print(f"DEBUG: Original input: {self.current}")
                
                # Replace symbols
                expr = self.current.replace('×', '*').replace('÷', '/')
                print(f"DEBUG: After symbol replace: {expr}")
                
                # Handle all trigonometric and logarithmic functions
                import re
                
                # sin, cos, tan - calculate and round to 1 decimal place
                def calc_sin(match):
                    try:
                        val = float(eval(match.group(1)))
                        result = round(math.sin(math.radians(val)), 1)
                        print(f"DEBUG sin: input={val}, result={result}")
                        return str(result)
                    except Exception as e:
                        print(f"ERROR in calc_sin: {e}")
                        raise
                
                def calc_cos(match):
                    try:
                        val = float(eval(match.group(1)))
                        result = round(math.cos(math.radians(val)), 1)
                        print(f"DEBUG cos: input={val}, result={result}")
                        return str(result)
                    except Exception as e:
                        print(f"ERROR in calc_cos: {e}")
                        raise
                
                def calc_tan(match):
                    try:
                        val = float(eval(match.group(1)))
                        result = round(math.tan(math.radians(val)), 1)
                        print(f"DEBUG tan: input={val}, result={result}")
                        return str(result)
                    except Exception as e:
                        print(f"ERROR in calc_tan: {e}")
                        raise
                
                def calc_cosec(match):
                    try:
                        val = float(eval(match.group(1)))
                        result = round(1/math.sin(math.radians(val)), 1)
                        return str(result)
                    except Exception as e:
                        print(f"ERROR in calc_cosec: {e}")
                        raise
                
                def calc_sec(match):
                    try:
                        val = float(eval(match.group(1)))
                        result = round(1/math.cos(math.radians(val)), 1)
                        return str(result)
                    except Exception as e:
                        print(f"ERROR in calc_sec: {e}")
                        raise
                
                def calc_cot(match):
                    try:
                        val = float(eval(match.group(1)))
                        result = round(1/math.tan(math.radians(val)), 1)
                        return str(result)
                    except Exception as e:
                        print(f"ERROR in calc_cot: {e}")
                        raise
                
                def calc_log(match):
                    try:
                        val = float(eval(match.group(1)))
                        result = round(math.log10(val), 1)
                        return str(result)
                    except Exception as e:
                        print(f"ERROR in calc_log: {e}")
                        raise
                
                def calc_ln(match):
                    try:
                        val = float(eval(match.group(1)))
                        result = round(math.log(val), 1)
                        return str(result)
                    except Exception as e:
                        print(f"ERROR in calc_ln: {e}")
                        raise
                
                expr = re.sub(r'sin\(([^)]+)\)', calc_sin, expr)
                print(f"DEBUG: After sin: {expr}")
                expr = re.sub(r'cos\(([^)]+)\)', calc_cos, expr)
                print(f"DEBUG: After cos: {expr}")
                expr = re.sub(r'tan\(([^)]+)\)', calc_tan, expr)
                print(f"DEBUG: After tan: {expr}")
                expr = re.sub(r'cosec\(([^)]+)\)', calc_cosec, expr)
                expr = re.sub(r'sec\(([^)]+)\)', calc_sec, expr)
                expr = re.sub(r'cot\(([^)]+)\)', calc_cot, expr)
                expr = re.sub(r'log\(([^)]+)\)', calc_log, expr)
                expr = re.sub(r'ln\(([^)]+)\)', calc_ln, expr)
                
                print(f"DEBUG: Final expression: {expr}")
                result = eval(expr)
                print(f"DEBUG: Result: {result}")
                
                self.result = str(result)
                self.display.delete(0, tk.END)
                # Format result nicely
                if isinstance(result, float):
                    if result == int(result):
                        self.display.insert(0, int(result))
                    else:
                        self.display.insert(0, round(result, 1))
                else:
                    self.display.insert(0, result)
                self.current = str(result)
            except Exception as e:
                print(f"MAIN ERROR: {e}")
                import traceback
                traceback.print_exc()
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")
                self.current = ""
                
        elif key in ['sin()', 'cos()', 'tan()', 'cosec()', 'sec()', 'cot()', 'log()', 'ln()']:
            # Add function with brackets and position cursor inside
            func_name = key[:-2]  # Remove () to get function name
            self.current += key
            self.display.delete(0, tk.END)
            self.display.insert(0, self.current)
            # Position cursor before the closing bracket
            insert_pos = len(self.current) - 1  # Position before )
            self.display.icursor(insert_pos)
            self.display.focus_set()
                
        elif key == '√':
            try:
                value = float(self.current) if self.current else 0
                result = math.sqrt(value)
                self.display.delete(0, tk.END)
                self.display.insert(0, result)
                self.current = str(result)
            except:
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")
                
        elif key == 'x²':
            try:
                value = float(self.current) if self.current else 0
                result = value ** 2
                self.display.delete(0, tk.END)
                self.display.insert(0, result)
                self.current = str(result)
            except:
                self.display.delete(0, tk.END)
                self.display.insert(0, "Error")
                
        else:
            # Numbers and operators
            # Get current cursor position from display
            cursor_pos = self.display.index(tk.INSERT)
            
            # Insert at cursor position in self.current
            self.current = self.current[:cursor_pos] + key + self.current[cursor_pos:]
            
            # Update display
            self.display.delete(0, tk.END)
            self.display.insert(0, self.current)
            
            # Move cursor after inserted character
            self.display.icursor(cursor_pos + len(key))
            self.display.focus_set()
    
    
    def open_algebra(self):
        # Create algebra window with 3-column layout
        algebra_win = tk.Toplevel(self.window)
        algebra_win.title("Algebra Formulas")
        algebra_win.geometry("580x400")  # Slightly narrower with equal columns
        algebra_win.configure(bg="#ecf0f1")
        
        # Title
        tk.Label(algebra_win, text="ALGEBRA SOLVER", 
                font=("Arial", 16, "bold"), bg="#3498db", 
                fg="white", pady=12).pack(fill="x")
        
        # Main container frame
        main_frame = tk.Frame(algebra_win, bg="#ecf0f1")
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # LEFT SECTION - Algebraic Expansions (2 columns)
        left_section = tk.Frame(main_frame, bg="#ecf0f1")
        left_section.pack(side="left", fill="both", expand=True, padx=(0, 5))
        
        tk.Label(left_section, text="⭐ Algebraic Expansions", 
                font=("Arial", 11, "bold"), bg="#3498db", fg="white",
                pady=8).pack(fill="x", pady=(0, 5))
        
        # Create 2-column grid for expansion formulas
        expansions_grid = tk.Frame(left_section, bg="#ecf0f1")
        expansions_grid.pack(fill="both", expand=True)
        
        # All expansion formulas in 2 columns
        expansions = [
            ("(a + b)²", "(a + b)²"),
            ("(a - b)²", "(a - b)²"),
            ("(a + b)³", "(a + b)³"),
            ("(a - b)³", "(a - b)³"),
            ("a² - b²", "a² - b²"),
            ("a³ + b³", "a³ + b³"),
            ("a³ - b³", "a³ - b³"),
            ("(a + b + c)²", "(a + b + c)²"),
            ("(a + b)(a - b)", "(a + b)(a - b)"),
            ("(x + a)(x + b)", "(x + a)(x + b)"),
        ]
        
        # Place in 2 columns with smaller width
        for idx, (display_text, formula_key) in enumerate(expansions):
            row = idx // 2
            col = idx % 2
            
            btn = tk.Button(expansions_grid, text=display_text, 
                          font=("Arial", 9), bg="#3498db", fg="white",
                          pady=6, relief="raised", bd=1, width=12,
                          command=lambda f=formula_key: self.calculate_expansion(f))
            btn.grid(row=row, column=col, padx=2, pady=2, sticky="ew")
        
        # Configure columns to expand equally
        expansions_grid.grid_columnconfigure(0, weight=1)
        expansions_grid.grid_columnconfigure(1, weight=1)
        
        # RIGHT SECTION - Other Formulas (1 column)
        right_section = tk.Frame(main_frame, bg="#ecf0f1", width=150)
        right_section.pack(side="right", fill="both", padx=(5, 0))
        right_section.pack_propagate(False)  # Maintain fixed width
        
        tk.Label(right_section, text="📊 Other Formulas", 
                font=("Arial", 11, "bold"), bg="#3498db", fg="white",
                pady=8).pack(fill="x", pady=(0, 5))
        
        # Create frame for other formulas (single column)
        other_frame = tk.Frame(right_section, bg="#ecf0f1")
        other_frame.pack(fill="both", expand=True)
        
        other_formulas = [
            ("Quadratic Equation", self.quadratic),
            ("Linear Equation", self.linear),
            ("Distance Formula", self.distance),
            ("Pythagorean Theorem", self.pythagoras),
            ("Slope of Line", self.slope),
        ]
        
        # Place in single column on right with same width as left columns
        for idx, (text, func) in enumerate(other_formulas):
            btn = tk.Button(other_frame, text=text, 
                          font=("Arial", 9), bg="#3498db", fg="white",
                          pady=6, relief="raised", bd=1, width=12,
                          command=func)
            btn.pack(padx=2, pady=2, fill="x")
    
    # Individual formula methods
    def formula_aplusb_sq(self):
        self.calculate_expansion("(a + b)²")
    
    def formula_aminusb_sq(self):
        self.calculate_expansion("(a - b)²")
    
    def formula_aplusb_cube(self):
        self.calculate_expansion("(a + b)³")
    
    def formula_aminusb_cube(self):
        self.calculate_expansion("(a - b)³")
    
    def formula_a2minusb2(self):
        self.calculate_expansion("a² - b²")
    
    def formula_a3plusb3(self):
        self.calculate_expansion("a³ + b³")
    
    def formula_a3minusb3(self):
        self.calculate_expansion("a³ - b³")
    
    def formula_abc_sq(self):
        self.calculate_expansion("(a + b + c)²")
    
    def calculate_expansion(self, formula):
        # Window for calculating specific expansion
        calc_win = tk.Toplevel(self.window)
        calc_win.title(f"Calculate {formula}")
        
        # Different heights for different formulas
        if formula in ["(a + b + c)²", "(x + a)(x + b)"]:
            calc_win.geometry("400x380")  # Taller for 3 inputs
        else:
            calc_win.geometry("400x350")  # Standard for 2 inputs
            
        calc_win.configure(bg="#ecf0f1")
        
        tk.Label(calc_win, text=f"Calculate: {formula}", 
                font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=15)
        
        # Input fields based on formula type
        if formula == "(a + b)²":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=7, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = a**2 + 2*a*b + b**2
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: (a + b)² = a² + 2ab + b²\n\n")
                    result_text.insert(tk.END, f"Given: a = {self.format_number(a)}, b = {self.format_number(b)}\n\n")
                    result_text.insert(tk.END, f"= ({self.format_number(a)})² + 2({self.format_number(a)})({self.format_number(b)}) + ({self.format_number(b)})²\n")
                    result_text.insert(tk.END, f"= {self.format_number(a**2)} + {self.format_number(2*a*b)} + {self.format_number(b**2)}\n")
                    result_text.insert(tk.END, f"\nResult = {self.format_number(result)}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "(a - b)²":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=7, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = a**2 - 2*a*b + b**2
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: (a - b)² = a² - 2ab + b²\n\n")
                    result_text.insert(tk.END, f"Given: a = {self.format_number(a)}, b = {self.format_number(b)}\n\n")
                    result_text.insert(tk.END, f"= ({self.format_number(a)})² - 2({self.format_number(a)})({self.format_number(b)}) + ({self.format_number(b)})²\n")
                    result_text.insert(tk.END, f"= {self.format_number(a**2)} - {self.format_number(2*a*b)} + {self.format_number(b**2)}\n")
                    result_text.insert(tk.END, f"\nResult = {self.format_number(result)}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "(a + b)³":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=7, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = a**3 + 3*a**2*b + 3*a*b**2 + b**3
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: (a + b)³ = a³ + 3a²b + 3ab² + b³\n\n")
                    result_text.insert(tk.END, f"Given: a = {self.format_number(a)}, b = {self.format_number(b)}\n\n")
                    result_text.insert(tk.END, f"= ({self.format_number(a)})³ + 3({self.format_number(a)})²({self.format_number(b)}) + 3({self.format_number(a)})({self.format_number(b)})² + ({self.format_number(b)})³\n")
                    result_text.insert(tk.END, f"= {self.format_number(a**3)} + {self.format_number(3*a**2*b)} + {self.format_number(3*a*b**2)} + {self.format_number(b**3)}\n")
                    result_text.insert(tk.END, f"\nResult = {self.format_number(result)}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "(a - b)³":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=7, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = a**3 - 3*a**2*b + 3*a*b**2 - b**3
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: (a - b)³ = a³ - 3a²b + 3ab² - b³\n\n")
                    result_text.insert(tk.END, f"Given: a = {self.format_number(a)}, b = {self.format_number(b)}\n\n")
                    result_text.insert(tk.END, f"= ({self.format_number(a)})³ - 3({self.format_number(a)})²({self.format_number(b)}) + 3({self.format_number(a)})({self.format_number(b)})² - ({self.format_number(b)})³\n")
                    result_text.insert(tk.END, f"= {self.format_number(a**3)} - {self.format_number(3*a**2*b)} + {self.format_number(3*a*b**2)} - {self.format_number(b**3)}\n")
                    result_text.insert(tk.END, f"\nResult = {self.format_number(result)}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "a² - b²":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=7, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = a**2 - b**2
                    factored = (a + b) * (a - b)
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: a² - b² = (a + b)(a - b)\n\n")
                    result_text.insert(tk.END, f"Given: a = {self.format_number(a)}, b = {self.format_number(b)}\n\n")
                    result_text.insert(tk.END, f"a² - b² = ({self.format_number(a)})² - ({self.format_number(b)})²\n")
                    result_text.insert(tk.END, f"= {self.format_number(a**2)} - {self.format_number(b**2)}\n")
                    result_text.insert(tk.END, f"= {result}\n\n")
                    result_text.insert(tk.END, f"Factored: ({self.format_number(a)} + {self.format_number(b)})({self.format_number(a)} - {self.format_number(b)}) = {factored}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "a³ + b³":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=7, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = a**3 + b**3
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: a³ + b³ = (a + b)(a² - ab + b²)\n\n")
                    result_text.insert(tk.END, f"Given: a = {self.format_number(a)}, b = {self.format_number(b)}\n\n")
                    result_text.insert(tk.END, f"a³ + b³ = ({self.format_number(a)})³ + ({self.format_number(b)})³\n")
                    result_text.insert(tk.END, f"= {self.format_number(a**3)} + {self.format_number(b**3)}\n")
                    result_text.insert(tk.END, f"= {result}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "a³ - b³":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=7, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = a**3 - b**3
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: a³ - b³ = (a - b)(a² + ab + b²)\n\n")
                    result_text.insert(tk.END, f"Given: a = {self.format_number(a)}, b = {self.format_number(b)}\n\n")
                    result_text.insert(tk.END, f"a³ - b³ = ({self.format_number(a)})³ - ({self.format_number(b)})³\n")
                    result_text.insert(tk.END, f"= {self.format_number(a**3)} - {self.format_number(b**3)}\n")
                    result_text.insert(tk.END, f"= {result}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "(a + b + c)²":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 12)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 12)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of c:", bg="#ecf0f1", 
                    font=("Arial", 12)).pack(pady=3)
            c_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            c_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=6, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    c = float(c_entry.get())
                    
                    result = a**2 + b**2 + c**2 + 2*a*b + 2*b*c + 2*c*a
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: (a+b+c)² = a²+b²+c²+2ab+2bc+2ca\n\n")
                    result_text.insert(tk.END, f"Given: a={a}, b={b}, c={c}\n\n")
                    result_text.insert(tk.END, f"={self.format_number(a**2)}+{self.format_number(b**2)}+{self.format_number(c**2)}+{2*a*b}+{2*b*c}+{2*c*a}\n")
                    result_text.insert(tk.END, f"\nResult = {self.format_number(result)}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "(a + b)(a - b)":
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=6, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = a**2 - b**2
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: (a + b)(a - b) = a² - b²\n\n")
                    result_text.insert(tk.END, f"Given: a = {self.format_number(a)}, b = {self.format_number(b)}\n\n")
                    result_text.insert(tk.END, f"= ({self.format_number(a)} + {self.format_number(b)})({self.format_number(a)} - {self.format_number(b)})\n")
                    result_text.insert(tk.END, f"= ({a+b})({a-b})\n")
                    result_text.insert(tk.END, f"= {self.format_number(a**2)} - {self.format_number(b**2)}\n")
                    result_text.insert(tk.END, f"\nResult = {self.format_number(result)}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
        
        elif formula == "(x + a)(x + b)":
            tk.Label(calc_win, text="Enter value of x:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            x_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            x_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of a:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            a_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            a_entry.pack(pady=3)
            
            tk.Label(calc_win, text="Enter value of b:", bg="#ecf0f1", 
                    font=("Arial", 11)).pack(pady=3)
            b_entry = tk.Entry(calc_win, font=("Arial", 12), width=15)
            b_entry.pack(pady=3)
            
            result_text = tk.Text(calc_win, height=6, width=40, 
                                 font=("Courier", 10))
            result_text.pack(pady=7)
            
            def solve():
                try:
                    x = float(x_entry.get())
                    a = float(a_entry.get())
                    b = float(b_entry.get())
                    
                    result = x**2 + (a+b)*x + a*b
                    
                    result_text.delete(1.0, tk.END)
                    result_text.insert(tk.END, f"Formula: (x+a)(x+b) = x²+(a+b)x+ab\n\n")
                    result_text.insert(tk.END, f"Given: x={self.format_number(x)}, a={a}, b={b}\n\n")
                    result_text.insert(tk.END, f"= {self.format_number(x**2)}+{(a+b)*x}+{a*b}\n")
                    result_text.insert(tk.END, f"\nResult = {self.format_number(result)}")
                except:
                    messagebox.showerror("Error", "Please enter valid numbers")
            
            tk.Button(calc_win, text="CALCULATE", command=solve, 
                     bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                     padx=20, pady=6).pack(pady=8)
    
    def quadratic(self):
        # Quadratic solver window
        win = tk.Toplevel(self.window)
        win.title("Quadratic Equation")
        win.geometry("400x380")
        win.configure(bg="#ecf0f1")
        
        tk.Label(win, text="Solve: ax² + bx + c = 0", font=("Arial", 14, "bold"),
                bg="#ecf0f1").pack(pady=15)
        
        # Input fields
        tk.Label(win, text="a:", bg="#ecf0f1", font=("Arial", 11)).pack()
        a_entry = tk.Entry(win, font=("Arial", 12), width=20)
        a_entry.pack(pady=3)
        
        tk.Label(win, text="b:", bg="#ecf0f1", font=("Arial", 11)).pack()
        b_entry = tk.Entry(win, font=("Arial", 12), width=20)
        b_entry.pack(pady=3)
        
        tk.Label(win, text="c:", bg="#ecf0f1", font=("Arial", 11)).pack()
        c_entry = tk.Entry(win, font=("Arial", 12), width=20)
        c_entry.pack(pady=3)
        
        result_label = tk.Text(win, bg="#ecf0f1", font=("Courier", 10), 
                              height=7, width=40, relief="flat")
        result_label.pack(pady=7)
        
        def solve():
            try:
                a = float(a_entry.get())
                b = float(b_entry.get())
                c = float(c_entry.get())
                
                discriminant = b**2 - 4*a*c
                
                result_label.delete(1.0, tk.END)
                result_label.insert(tk.END, f"Equation: {self.format_number(a)}x² + {self.format_number(b)}x + {self.format_number(c)} = 0\n\n")
                result_label.insert(tk.END, f"Discriminant = {self.format_number(discriminant)}\n\n")
                
                if discriminant > 0:
                    x1 = (-b + math.sqrt(discriminant)) / (2*a)
                    x2 = (-b - math.sqrt(discriminant)) / (2*a)
                    result_label.insert(tk.END, "Two real solutions:\n")
                    result_label.insert(tk.END, f"x₁ = {self.format_number(x1)}\n")
                    result_label.insert(tk.END, f"x₂ = {self.format_number(x2)}")
                elif discriminant == 0:
                    x = -b / (2*a)
                    result_label.insert(tk.END, "One real solution:\n")
                    result_label.insert(tk.END, f"x = {self.format_number(x)}")
                else:
                    real_part = -b / (2*a)
                    imag_part = math.sqrt(abs(discriminant)) / (2*a)
                    result_label.insert(tk.END, "Two complex solutions:\n")
                    result_label.insert(tk.END, f"x₁ = {self.format_number(real_part)} + {self.format_number(imag_part)}i\n")
                    result_label.insert(tk.END, f"x₂ = {self.format_number(real_part)} - {self.format_number(imag_part)}i")
            except:
                messagebox.showerror("Error", "Invalid input")
        
        tk.Button(win, text="SOLVE", command=solve, bg="#27ae60", 
                 fg="white", font=("Arial", 11, "bold")).pack(pady=8)
    
    def linear(self):
        # Linear equation solver
        win = tk.Toplevel(self.window)
        win.title("Linear Equation")
        win.geometry("400x280")
        win.configure(bg="#ecf0f1")
        
        tk.Label(win, text="Solve: ax + b = 0", font=("Arial", 14, "bold"),
                bg="#ecf0f1").pack(pady=10)
        
        tk.Label(win, text="a:", bg="#ecf0f1", font=("Arial", 11)).pack()
        a_entry = tk.Entry(win, font=("Arial", 12), width=20)
        a_entry.pack(pady=3)
        
        tk.Label(win, text="b:", bg="#ecf0f1", font=("Arial", 11)).pack()
        b_entry = tk.Entry(win, font=("Arial", 12), width=20)
        b_entry.pack(pady=3)
        
        result_label = tk.Text(win, bg="#ecf0f1", font=("Courier", 10), 
                              height=5, width=40, relief="flat")
        result_label.pack(pady=7)
        
        def solve():
            try:
                a = float(a_entry.get())
                b = float(b_entry.get())
                x = -b / a
                result_label.delete(1.0, tk.END)
                result_label.insert(tk.END, f"Equation: {self.format_number(a)}x + {self.format_number(b)} = 0\n\n")
                result_label.insert(tk.END, f"Solution: x = {self.format_number(x)}")
            except:
                messagebox.showerror("Error", "Invalid input")
        
        tk.Button(win, text="SOLVE", command=solve, bg="#27ae60",
                 fg="white", font=("Arial", 11, "bold"),
                 padx=20, pady=6).pack(pady=8)
    
    def distance(self):
        # Distance formula
        win = tk.Toplevel(self.window)
        win.title("Distance Formula")
        win.geometry("400x380")
        win.configure(bg="#ecf0f1")
        
        tk.Label(win, text="Distance Between Points", font=("Arial", 14, "bold"),
                bg="#ecf0f1").pack(pady=10)
        
        tk.Label(win, text="Point 1 - x₁:", bg="#ecf0f1").pack()
        x1_entry = tk.Entry(win, font=("Arial", 12), width=20)
        x1_entry.pack(pady=2)
        
        tk.Label(win, text="Point 1 - y₁:", bg="#ecf0f1").pack()
        y1_entry = tk.Entry(win, font=("Arial", 12), width=20)
        y1_entry.pack(pady=2)
        
        tk.Label(win, text="Point 2 - x₂:", bg="#ecf0f1").pack()
        x2_entry = tk.Entry(win, font=("Arial", 12), width=20)
        x2_entry.pack(pady=2)
        
        tk.Label(win, text="Point 2 - y₂:", bg="#ecf0f1").pack()
        y2_entry = tk.Entry(win, font=("Arial", 12), width=20)
        y2_entry.pack(pady=2)
        
        result_label = tk.Text(win, bg="#ecf0f1", font=("Courier", 10), 
                              height=5, width=40, relief="flat")
        result_label.pack(pady=7)
        
        def solve():
            try:
                x1 = float(x1_entry.get())
                y1 = float(y1_entry.get())
                x2 = float(x2_entry.get())
                y2 = float(y2_entry.get())
                
                distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)
                result_label.delete(1.0, tk.END)
                result_label.insert(tk.END, f"Point 1: ({self.format_number(x1)}, {self.format_number(y1)})\n")
                result_label.insert(tk.END, f"Point 2: ({self.format_number(x2)}, {self.format_number(y2)})\n\n")
                result_label.insert(tk.END, f"Distance = {self.format_number(distance)}")
            except:
                messagebox.showerror("Error", "Invalid input")
        
        tk.Button(win, text="CALCULATE", command=solve, bg="#27ae60",
                 fg="white", font=("Arial", 11, "bold"),
                 padx=20, pady=6).pack(pady=8)
    
    def pythagoras(self):
        # Pythagorean theorem
        win = tk.Toplevel(self.window)
        win.title("Pythagorean Theorem")
        win.geometry("400x380")
        win.configure(bg="#ecf0f1")
        
        tk.Label(win, text="a² + b² = c²", font=("Arial", 14, "bold"),
                bg="#ecf0f1").pack(pady=10)
        tk.Label(win, text="(Leave one blank to solve for it)", 
                bg="#ecf0f1", font=("Arial", 10, "italic")).pack()
        
        tk.Label(win, text="Side a:", bg="#ecf0f1").pack()
        a_entry = tk.Entry(win, font=("Arial", 12), width=20)
        a_entry.pack(pady=3)
        
        tk.Label(win, text="Side b:", bg="#ecf0f1").pack()
        b_entry = tk.Entry(win, font=("Arial", 12), width=20)
        b_entry.pack(pady=3)
        
        tk.Label(win, text="Hypotenuse c:", bg="#ecf0f1").pack()
        c_entry = tk.Entry(win, font=("Arial", 12), width=20)
        c_entry.pack(pady=3)
        
        result_label = tk.Text(win, bg="#ecf0f1", font=("Courier", 10), 
                              height=6, width=40, relief="flat")
        result_label.pack(pady=7)
        
        def solve():
            try:
                a = a_entry.get()
                b = b_entry.get()
                c = c_entry.get()
                
                if a and b and not c:
                    result = math.sqrt(float(a)**2 + float(b)**2)
                    result_label.delete(1.0, tk.END)
                    result_label.insert(tk.END, f"Given: a={a}, b={b}\n\n")
                    result_label.insert(tk.END, f"c = {self.format_number(result)}")
                elif a and c and not b:
                    result = math.sqrt(float(c)**2 - float(a)**2)
                    result_label.delete(1.0, tk.END)
                    result_label.insert(tk.END, f"Given: a={a}, c={c}\n\n")
                    result_label.insert(tk.END, f"b = {self.format_number(result)}")
                elif b and c and not a:
                    result = math.sqrt(float(c)**2 - float(b)**2)
                    result_label.delete(1.0, tk.END)
                    result_label.insert(tk.END, f"Given: b={b}, c={c}\n\n")
                    result_label.insert(tk.END, f"a = {self.format_number(result)}")
                else:
                    messagebox.showwarning("Input", "Enter exactly 2 values")
            except:
                messagebox.showerror("Error", "Invalid input")
        
        tk.Button(win, text="SOLVE", command=solve, bg="#27ae60",
                 fg="white", font=("Arial", 11, "bold"),
                 padx=20, pady=6).pack(pady=8)
    
    def slope(self):
        # Slope calculator
        win = tk.Toplevel(self.window)
        win.title("Slope of Line")
        win.geometry("400x380")
        win.configure(bg="#ecf0f1")
        
        tk.Label(win, text="Slope: m = (y₂-y₁)/(x₂-x₁)", 
                font=("Arial", 14, "bold"), bg="#ecf0f1").pack(pady=10)
        
        tk.Label(win, text="x₁:", bg="#ecf0f1").pack()
        x1_entry = tk.Entry(win, font=("Arial", 12), width=20)
        x1_entry.pack(pady=2)
        
        tk.Label(win, text="y₁:", bg="#ecf0f1").pack()
        y1_entry = tk.Entry(win, font=("Arial", 12), width=20)
        y1_entry.pack(pady=2)
        
        tk.Label(win, text="x₂:", bg="#ecf0f1").pack()
        x2_entry = tk.Entry(win, font=("Arial", 12), width=20)
        x2_entry.pack(pady=2)
        
        tk.Label(win, text="y₂:", bg="#ecf0f1").pack()
        y2_entry = tk.Entry(win, font=("Arial", 12), width=20)
        y2_entry.pack(pady=2)
        
        result_label = tk.Text(win, bg="#ecf0f1", font=("Courier", 10), 
                              height=5, width=40, relief="flat")
        result_label.pack(pady=7)
        
        def solve():
            try:
                x1 = float(x1_entry.get())
                y1 = float(y1_entry.get())
                x2 = float(x2_entry.get())
                y2 = float(y2_entry.get())
                
                if x2 - x1 == 0:
                    result_label.delete(1.0, tk.END)
                    result_label.insert(tk.END, "Undefined (vertical line)")
                else:
                    slope = (y2 - y1) / (x2 - x1)
                    result_label.delete(1.0, tk.END)
                    result_label.insert(tk.END, f"Points: ({self.format_number(x1)},{self.format_number(y1)}) and ({self.format_number(x2)},{self.format_number(y2)})\n\n")
                    result_label.insert(tk.END, f"Slope = {self.format_number(slope)}")
            except:
                messagebox.showerror("Error", "Invalid input")
        
        tk.Button(win, text="CALCULATE", command=solve, bg="#27ae60",
                 fg="white", font=("Arial", 11, "bold"),
                 padx=20, pady=6).pack(pady=8)
    
    def run(self):
        self.window.mainloop()

# Run the calculator
if __name__ == "__main__":
    calc = SimpleCasioCalculator()
    calc.run()
