import tkinter as tk
from tkinter import messagebox

# Element class to store data about each element, including atomic number
class Element:
    def __init__(self, name, symbol, atomic_number, atomic_weight, atomic_radius, row, col, group, category, valency):
        self.name = name
        self.symbol = symbol
        self.atomic_number = atomic_number
        self.atomic_weight = atomic_weight
        self.atomic_radius = atomic_radius
        self.row = row
        self.col = col
        self.group = group
        self.category = category
        self.valency = valency

    def get_info(self):
        return (f"Name: {self.name}\n"
                f"Symbol: {self.symbol}\n"
                f"Atomic Number: {self.atomic_number}\n"
                f"Atomic Weight: {self.atomic_weight}\n"
                f"Atomic Radius: {self.atomic_radius} pm\n"
                f"Valency: {self.valency}")

# colors for different element categories
category_colors = {
    "Alkali Metal": "lightcoral",
    "Alkaline Earth Metal": "lightgreen",
    "Transition Metal": "lightblue",
    "Post-Transition Metal": "lightyellow",
    "Metalloid": "lightpink",
    "Nonmetal": "lightcyan",
    "Noble Gas": "violet",
    "Lanthanide": "lightgrey",
    "Actinide": "lightgoldenrodyellow"
}

# Create the list of all 118 elements with atomic number and category
elements = [
    # Row 1
    Element("Hydrogen", "H", 1, 1.008, 53.0, 0, 0, 0, "Nonmetal", 1),
    Element("Helium", "He", 2, 4.0026, 31.0, 0, 17, 17, "Noble Gas", 0),
    # Row 2
    Element("Lithium", "Li", 3, 6.94, 167.0, 1, 0, 0, "Alkali Metal", 1),
    Element("Beryllium", "Be", 4, 9.0122, 112.0, 1, 1, 1, "Alkaline Earth Metal", 2),
    Element("Boron", "B", 5, 10.81, 87.0, 1, 12, 12, "Metalloid", 3),
    Element("Carbon", "C", 6, 12.011, 67.0, 1, 13, 13, "Nonmetal", 4),
    Element("Nitrogen", "N", 7, 14.007, 56.0, 1, 14, 14, "Nonmetal", 3),
    Element("Oxygen", "O", 8, 15.999, 48.0, 1, 15, 15, "Nonmetal", 2),
    Element("Fluorine", "F", 9, 18.998, 42.0, 1, 16, 16, "Nonmetal", 1),
    Element("Neon", "Ne", 10, 20.180, 38.0, 1, 17, 17, "Noble Gas", 0),
    # Row 3
    Element("Sodium", "Na", 11, 22.990, 186.0, 2, 0, 0, "Alkali Metal", 1),
    Element("Magnesium", "Mg", 12, 24.305, 160.0, 2, 1, 1, "Alkaline Earth Metal", 2),
    Element("Aluminum", "Al", 13, 26.982, 143.0, 2, 12, 12, "Post-Transition Metal", 3),
    Element("Silicon", "Si", 14, 28.085, 118.0, 2, 13, 13, "Metalloid", 4),
    Element("Phosphorus", "P", 15, 30.974, 110.0, 2, 14, 14, "Nonmetal", 3),
    Element("Sulfur", "S", 16, 32.06, 104.0, 2, 15, 15, "Nonmetal", 2),
    Element("Chlorine", "Cl", 17, 35.45, 99.0, 2, 16, 16, "Nonmetal", 1),
    Element("Argon", "Ar", 18, 39.948, 71.0, 2, 17, 17, "Noble Gas", 0),
    # Row 4
    Element("Potassium", "K", 19, 39.098, 303.0, 3, 0, 0, "Alkali Metal", 1),
    Element("Calcium", "Ca", 20, 40.078, 197.0, 3, 1, 1, "Alkaline Earth Metal", 2),
    Element("Scandium", "Sc", 21, 44.956, 162.0, 3, 2, 2, "Transition Metal", 3),
    Element("Titanium", "Ti", 22, 47.867, 140.0, 3, 3, 3, "Transition Metal", 4),
    Element("Vanadium", "V", 23, 50.942, 121.0, 3, 4, 4, "Transition Metal", 5),
    Element("Chromium", "Cr", 24, 52.0, 118.0, 3, 5, 5, "Transition Metal", 3),
    Element("Manganese", "Mn", 25, 54.938, 127.0, 3, 6, 6, "Transition Metal", 2),
    Element("Iron", "Fe", 26, 55.845, 126.0, 3, 7, 7, "Transition Metal", 2),
    Element("Cobalt", "Co", 27, 58.933, 125.0, 3, 8, 8, "Transition Metal", 2),
    Element("Nickel", "Ni", 28, 58.693, 124.0, 3, 9, 9, "Transition Metal", 2),
    Element("Copper", "Cu", 29, 63.546, 128.0, 3, 10, 10, "Transition Metal", 1),
    Element("Zinc", "Zn", 30, 65.38, 139.0, 3, 11, 11, "Transition Metal", 2),
    Element("Gallium", "Ga", 31, 69.723, 135.0, 3, 12, 12, "Post-Transition Metal", 3),
    Element("Germanium", "Ge", 32, 72.63, 122.0, 3, 13, 13, "Metalloid", 4),
    Element("Arsenic", "As", 33, 74.922, 119.0, 3, 14, 14, "Metalloid", 3),
    Element("Selenium", "Se", 34, 78.971, 116.0, 3, 15, 15, "Nonmetal", 2),
    Element("Bromine", "Br", 35, 79.904, 114.0, 3, 16, 16, "Nonmetal", 1),
    Element("Krypton", "Kr", 36, 83.798, 103.0, 3, 17, 17, "Noble Gas", 0),
    # Row 5
    Element("Rubidium", "Rb", 37, 85.468, 303.0, 4, 0, 0, "Alkali Metal", 1),
    Element("Strontium", "Sr", 38, 87.62, 215.0, 4, 1, 1, "Alkaline Earth Metal", 2),
    Element("Yttrium", "Y", 39, 88.906, 180.0, 4, 2, 2, "Transition Metal", 3),
    Element("Zirconium", "Zr", 40, 91.224, 160.0, 4, 3, 3, "Transition Metal", 4),
    Element("Niobium", "Nb", 41, 92.906, 146.0, 4, 4, 4, "Transition Metal", 5),
    Element("Molybdenum", "Mo", 42, 95.95, 139.0, 4, 5, 5, "Transition Metal", 6),
    Element("Technetium", "Tc", 43, 98.0, 136.0, 4, 6, 6, "Transition Metal", 7),
    Element("Ruthenium", "Ru", 44, 101.07, 137.0, 4, 7, 7, "Transition Metal", 3),
    Element("Rhodium", "Rh", 45, 102.91, 135.0, 4, 8, 8, "Transition Metal", 3),
    Element("Palladium", "Pd", 46, 106.42, 139.0, 4, 9, 9, "Transition Metal", 2),
    Element("Silver", "Ag", 47, 107.868, 160.0, 4, 10, 10, "Transition Metal", 1),
    Element("Cadmium", "Cd", 48, 112.41, 155.0, 4, 11, 11, "Transition Metal", 2),
    Element("Indium", "In", 49, 114.82, 193.0, 4, 12, 12, "Post-Transition Metal", 3),
    Element("Tin", "Sn", 50, 118.71, 217.0, 4, 13, 13, "Post-Transition Metal", 4),
    Element("Antimony", "Sb", 51, 121.76, 206.0, 4, 14, 14, "Metalloid", 3),
    Element("Tellurium", "Te", 52, 127.60, 198.0, 4, 15, 15, "Metalloid", 2),
    Element("Iodine", "I", 53, 126.90, 198.0, 4, 16, 16, "Nonmetal", 1),
    Element("Xenon", "Xe", 54, 131.29, 216.0, 4, 17, 17, "Noble Gas", 0),
    # Row 6
    Element("Cesium", "Cs", 55, 132.91, 303.0, 5, 0, 0, "Alkali Metal", 1),
    Element("Barium", "Ba", 56, 137.33, 253.0, 5, 1, 1, "Alkaline Earth Metal", 2),
    # Placeholder for Lanthanides (will add a marker)
    Element("Hafnium", "Hf", 72, 178.49, 159.0, 5, 3, 3, "Transition Metal", 4),
    Element("Tantalum", "Ta", 73, 180.95, 149.0, 5, 4, 4, "Transition Metal", 5),
    Element("Tungsten", "W", 74, 183.84, 139.0, 5, 5, 5, "Transition Metal", 6),
    Element("Rhenium", "Re", 75, 186.21, 137.0, 5, 6, 6, "Transition Metal", 7),
    Element("Osmium", "Os", 76, 190.23, 135.0, 5, 7, 7, "Transition Metal", 4),
    Element("Iridium", "Ir", 77, 192.22, 136.0, 5, 8, 8, "Transition Metal", 3),
    Element("Platinum", "Pt", 78, 195.08, 139.0, 5, 9, 9, "Transition Metal", 2),
    Element("Gold", "Au", 79, 196.97, 144.0, 5, 10, 10, "Transition Metal", 1),
    Element("Mercury", "Hg", 80, 200.59, 155.0, 5, 11, 11, "Transition Metal", 2),
    Element("Thallium", "Tl", 81, 204.38, 171.0, 5, 12, 12, "Post-Transition Metal", 3),
    Element("Lead", "Pb", 82, 207.2, 175.0, 5, 13, 13, "Post-Transition Metal", 4),
    Element("Bismuth", "Bi", 83, 208.98, 155.0, 5, 14, 14, "Post-Transition Metal", 3),
    Element("Polonium", "Po", 84, 209.0, 167.0, 5, 15, 15, "Post-Transition Metal", 2),
    Element("Astatine", "At", 85, 210.0, 150.0, 5, 16, 16, "Metalloid", 1),
    Element("Radon", "Rn", 86, 222.0, 150.0, 5, 17, 17, "Noble Gas", 0),
    # Row 7
    Element("Francium", "Fr", 87, 223.0, 348.0, 6, 0, 0, "Alkali Metal", 1),
    Element("Radium", "Ra", 88, 226.0, 283.0, 6, 1, 1, "Alkaline Earth Metal", 2),
    # Placeholder for Actinides (will add a marker)
    Element("Rutherfordium", "Rf", 104, 267.0, 157.0, 6, 3, 3, "Transition Metal", 4),
    Element("Dubnium", "Db", 105, 268.0, 155.0, 6, 4, 4, "Transition Metal", 5),
    Element("Seaborgium", "Sg", 106, 269.0, 154.0, 6, 5, 5, "Transition Metal", 6),
    Element("Bohrium", "Bh", 107, 270.0, 153.0, 6, 6, 6, "Transition Metal", 7),
    Element("Hassium", "Hs", 108, 277.0, 152.0, 6, 7, 7, "Transition Metal", 8),
    Element("Meitnerium", "Mt", 109, 278.0, 151.0, 6, 8, 8, "Transition Metal", 3),
    Element("Darmstadtium", "Ds", 110, 281.0, 150.0, 6, 9, 9, "Transition Metal", 2),
    Element("Roentgenium", "Rg", 111, 282.0, 149.0, 6, 10, 10, "Transition Metal", 1),
    Element("Copernicium", "Cn", 112, 285.0, 148.0, 6, 11, 11, "Transition Metal", 2),
    Element("Nihonium", "Nh", 113, 286.0, 147.0, 6, 12, 12, "Post-Transition Metal", 3),
    Element("Flerovium", "Fl", 114, 289.0, 146.0, 6, 13, 13, "Post-Transition Metal", 4),
    Element("Moscovium", "Mc", 115, 290.0, 145.0, 6, 14, 14, "Post-Transition Metal", 3),
    Element("Livermorium", "Lv", 116, 293.0, 144.0, 6, 15, 15, "Post-Transition Metal", 2),
    Element("Tennessine", "Ts", 117, 294.0, 143.0, 6, 16, 16, "Metalloid", 1),
    Element("Oganesson", "Og", 118, 294.0, 142.0, 6, 17, 17, "Noble Gas", 0),
    # Row 8: Lanthanides (La to Lu)
    Element("Lanthanum", "La", 57, 138.91, 200.0, 8, 0, 2, "Lanthanide", 3),
    Element("Cerium", "Ce", 58, 140.12, 198.0, 8, 1, 2, "Lanthanide", 3),
    Element("Praseodymium", "Pr", 59, 140.91, 195.0, 8, 2, 2, "Lanthanide", 3),
    Element("Neodymium", "Nd", 60, 144.24, 194.0, 8, 3, 2, "Lanthanide", 3),
    Element("Promethium", "Pm", 61, 145.0, 192.0, 8, 4, 2, "Lanthanide", 3),
    Element("Samarium", "Sm", 62, 150.36, 190.0, 8, 5, 2, "Lanthanide", 3),
    Element("Europium", "Eu", 63, 151.98, 189.0, 8, 6, 2, "Lanthanide", 3),
    Element("Gadolinium", "Gd", 64, 157.25, 188.0, 8, 7, 2, "Lanthanide", 3),
    Element("Terbium", "Tb", 65, 158.93, 187.0, 8, 8, 2, "Lanthanide", 3),
    Element("Dysprosium", "Dy", 66, 162.50, 185.0, 8, 9, 2, "Lanthanide", 3),
    Element("Holmium", "Ho", 67, 164.93, 183.0, 8, 10, 2, "Lanthanide", 3),
    Element("Erbium", "Er", 68, 167.26, 182.0, 8, 11, 2, "Lanthanide", 3),
    Element("Thulium", "Tm", 69, 168.93, 181.0, 8, 12, 2, "Lanthanide", 3),
    Element("Ytterbium", "Yb", 70, 173.04, 179.0, 8, 13, 2, "Lanthanide", 3),
    Element("Lutetium", "Lu", 71, 175.00, 177.0, 8, 14, 2, "Lanthanide", 3),
    # Row 9: Actinides (Ac to Lr)
    Element("Actinium", "Ac", 89, 227.0, 195.0, 9, 0, 2, "Actinide", 3),
    Element("Thorium", "Th", 90, 232.04, 180.0, 9, 1, 2, "Actinide", 4),
    Element("Protactinium", "Pa", 91, 231.04, 180.0, 9, 2, 2, "Actinide", 5),
    Element("Uranium", "U", 92, 238.03, 186.0, 9, 3, 2, "Actinide", 6),
    Element("Neptunium", "Np", 93, 237.0, 155.0, 9, 4, 2, "Actinide", 5),
    Element("Plutonium", "Pu", 94, 244.0, 159.0, 9, 5, 2, "Actinide", 4),
    Element("Americium", "Am", 95, 243.0, 173.0, 9, 6, 2, "Actinide", 3),
    Element("Curium", "Cm", 96, 247.0, 174.0, 9, 7, 2, "Actinide", 3),
    Element("Berkelium", "Bk", 97, 247.0, 170.0, 9, 8, 2, "Actinide", 3),
    Element("Californium", "Cf", 98, 251.0, 186.0, 9, 9, 2, "Actinide", 3),
    Element("Einsteinium", "Es", 99, 252.0, 186.0, 9, 10, 2, "Actinide", 3),
    Element("Fermium", "Fm", 100, 257.0, 186.0, 9, 11, 2, "Actinide", 3),
    Element("Mendelevium", "Md", 101, 258.0, 186.0, 9, 12, 2, "Actinide", 3),
    Element("Nobelium", "No", 102, 259.0, 186.0, 9, 13, 2, "Actinide", 2),
    Element("Lawrencium", "Lr", 103, 262.0, 186.0, 9, 14, 2, "Actinide", 3),
]
# Tkinter root window
root = tk.Tk()
root.title("Interactive Periodic Table")
root.geometry("1400x900")

# Calculate slightly larger button size and font size
button_width = 7  
button_height = 3 
font_size = 10     

# Add a title label
title_label = tk.Label(root, text="Periodic Table of Elements", font=("Arial", font_size + 10, "bold"))
title_label.grid(row=0, column=0, columnspan=18, pady=(10, 20))

# Function to display element information
def display_element_info(element):
    messagebox.showinfo(element.name, element.get_info())

# Add markers for Lanthanides and Actinides in the main table
lanthanide_marker = tk.Button(root, text="57-71", width=button_width, height=button_height, bg=category_colors["Lanthanide"],
                              font=("Arial", font_size), command=lambda: messagebox.showinfo("Lanthanides", "Elements 57-71 (La to Lu) are below"))
lanthanide_marker.grid(row=5, column=2, padx=2, pady=2)

actinide_marker = tk.Button(root, text="89-103", width=button_width, height=button_height, bg=category_colors["Actinide"],
                            font=("Arial", font_size), command=lambda: messagebox.showinfo("Actinides", "Elements 89-103 (Ac to Lr) are below"))
actinide_marker.grid(row=6, column=2, padx=2, pady=2)

# Create buttons for each element
for elem in elements:
    # Display atomic number and symbol on the button
    button_text = f"{elem.atomic_number}\n{elem.symbol}"
    button = tk.Button(root, text=button_text, width=button_width, height=button_height,
                       font=("Arial", font_size), bg=category_colors[elem.category],
                       command=lambda elem=elem: display_element_info(elem))
    button.grid(row=elem.row, column=elem.col, padx=2, pady=2)

# Run the application
root.mainloop()