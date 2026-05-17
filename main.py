import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
from pathlib import Path

class DreamLifeSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Dream Life Simulator")
        self.root.geometry("900x800")
        self.root.configure(bg="#000000")
        
        # Selection variables
        self.selected_country = None
        self.selected_city = None
        self.selected_neighbourhood = None
        
        # Game data structure - 3 countries, 3 cities each, 3 neighbourhoods each
        self.game_data = {
            # ===== USA =====
            "USA": {
                "name": "USA",
                "image": "usa.jpg",
                "cities": {
                    "New York City": {
                        "image": "nyc.jpg",
                        "neighbourhoods": {
                            "Manhattan": {"image": "man.jpg", "description": "Biggest Financial Hub"},
                            "Tribeca": {"image": "tribeca.jpg", "description": "Old money residences"},
                            "Greenwich": {"image": "green.jpg", "description": "Peaceful, Green region"}
                        }
                    },
                    "Los Angeles": {
                        "image": "la.jpg",
                        "neighbourhoods": {
                            "Beverly Hills": {"image": "beverly.jpg", "description": "Luxury area"},
                            "Malibu": {"image": "malibu.jpg", "description": "Entertainment hub"},
                            "Hollywood": {"image": "holly.jpg", "description": "dddddd"}
                        }
                    },
                    "Miami": {
                        "image": "miami.jpg",
                        "neighbourhoods": {
                            "Indian Creek Island": {"image": "creek.jpg", "description": "Beach and nightlife"},
                            "Fisher Island": {"image": "fisher.jpg", "description": "Artistic district"},
                            "Coconut Grove": {"image": "grove.jpg", "description": "Upscale residential"}
                        }
                    }
                }
            },
            # ===== INDIA =====
            "India": {
                "name": "India",
                "image": "india.jpg",
                "cities": {
                    "Mumbai": {
                        "image": "mumbai.jpg",
                        "neighbourhoods": {
                            "Altamount Road": {"image": "alta.jpg", "description": "Historic and coastal"},
                            "Bandra": {"image": "bandra.jpg", "description": "Modern and upscale"},
                            "Malabar Hills": {"image": "malabar.jpg", "description": "Vibrant commercial area"}
                        }
                    },
                    "New Delhi": {
                        "image": "delhi.jpg",
                        "neighbourhoods": {
                            "Golf Links": {"image": "golf.jpg", "description": "Historic and traditional"},
                            "Lutyen's Delhi": {"image": "lutyen.jpg", "description": "Modern capital area"},
                            "Jor Bagh": {"image": "jor.jpg", "description": "Central business district"}
                        }
                    },
                    "Bangalore": {
                        "image": "bang.jpg",
                        "neighbourhoods": {
                            "Indiranagar": {"image": "indira.jpg", "description": "IT hub area"},
                            "Koramangala": {"image": "kora.jpg", "description": "Startup district"},
                            "Whitefield": {"image": "white.jpg", "description": "Tech corridor"}
                        }
                    }
                }
            },
            # ===== UNITED KINGDOM =====
            "United Kingdom": {
                "name": "United Kingdom",
                "image": "uk.jpg",
                "cities": {
                    "London": {
                        "image": "london.jpg",
                        "neighbourhoods": {
                            "Mayfair": {"image": "mayfair.jpg", "description": "Historical and royal"},
                            "Belgravia": {"image": "belgravia.jpg", "description": "Creative and vibrant"},
                            "Chelsea": {"image": "chelsea.jpg", "description": "Upscale residential"}
                        }
                    },
                    "Manchester": {
                        "image": "manc.jpg",
                        "neighbourhoods": {
                            "Alderely Edge": {"image": "edge.jpg", "description": "Business district"},
                            "Hale": {"image": "hale.jpg", "description": "Creative area"},
                            "Castlefield": {"image": "castle.jpg", "description": "Historic waterside"}
                        }
                    },
                    "Edinburgh": {
                        "image": "edin.jpg",
                        "neighbourhoods": {
                            "The grange": {"image": "grange.jpg", "description": "Medieval and historic"},
                            "New Town": {"image": "new.jpg", "description": "Georgian elegance"},
                            "Ravelstone": {"image": "ravel.jpg", "description": "Coastal waterfront"}
                        }
                    }
                }
            },
            # ===== GERMANY =====
            "Germany": {
                "name": "Germany",
                "image": "germany.jpg",
                "cities": {
                    "Munich": {
                        "image": "munich.jpg",
                        "neighbourhoods": {
                            "Gruenwald": {"image": "gruenwald.jpg", "description": "Historic and upscale"},
                            "Altsdatd-Lehel": {"image": "altsdatdlehel.jpg", "description": "Bohemian district"},
                            "Herzopark": {"image": "herzopark.jpg", "description": "Old town charm"}
                        }
                    },
                    "Frankfurt": {
                        "image": "frankfurt.jpg",
                        "neighbourhoods": {
                            "Westendsued": {"image": "westendsued.jpg", "description": "Financial district"},
                            "Sachsenhausen": {"image": "sachsenhausennord.jpg", "description": "Cultural hub"},
                            "Nordend": {"image": "nordend.jpg", "description": "Trendy residential"}
                        }
                    },
                    "Berlin": {
                        "image": "berlin.jpg",
                        "neighbourhoods": {
                            "Charlottenburg": {"image": "charlottenburg.jpg", "description": "Elbe riverside"},
                            "Dahlem": {"image": "dahlem.jpg", "description": "Upscale area"},
                            "Prenz Lauerberg": {"image": "prenzlauerberg.jpg", "description": "Historic warehouse district"}
                        }
                    }
                }
            },
            # ===== JAPAN =====
            "Japan": {
                "name": "Japan",
                "image": "japan.jpg",
                "cities": {
                    "Tokyo": {
                        "image": "tokyo.jpg",
                        "neighbourhoods": {
                            "Minami Azabu": {"image": "minamiazabu.jpg", "description": "Modern business hub"},
                            "Moto Azabu": {"image": "motoazabu.jpg", "description": "Youth culture"},
                            "Shibakoen": {"image": "shibakoen.jpg", "description": "Upscale residential"}
                        }
                    },
                    "Osaka": {
                        "image": "osaka.jpg",
                        "neighbourhoods": {
                            "kitahama": {"image": "kitahama.jpg", "description": "Shopping district"},
                            "Tezukayama": {"image": "tezukayama.jpg", "description": "Entertainment hub"},
                            "Umeda": {"image": "umeda.jpg", "description": "Business center"}
                        }
                    },
                    "Nagoya": {
                        "image": "nagoya.jpg",
                        "neighbourhoods": {
                            "Sakae": {"image": "Sakae.jpg", "description": "Traditional district"},
                            "Meieki": {"image": "meieki.jpg", "description": "Historic temples"},
                            "Kakuozan": {"image": "kakuozan.jpg", "description": "Natural beauty"}
                        }
                    }
                }
            },
            # ===== MIDDLE EAST =====
            "Middle East": {
                "name": "Middle East",
                "image": "middle.jpg",
                "cities": {
                    "Dubai": {
                        "image": "dubai.jpg",
                        "neighbourhoods": {
                            "Emirates Hills": {"image": "emirates.jpg", "description": "Luxury island living"},
                            "Downtown Dubai": {"image": "downtown.jpg", "description": "City center"},
                            "Dubai Marina": {"image": "marina.jpg", "description": "Waterfront lifestyle"}
                        }
                    },
                    "Abu Dhabi": {
                        "image": "abudhabi.jpg",
                        "neighbourhoods": {
                            "Al Raha Beach": {"image": "alrahabeach.jpg", "description": "Coastal elegance"},
                            "Saadiyat Island": {"image": "saadiyatisland.jpg", "description": "Beach promenade"},
                            "Yas Island": {"image": "yasisland.jpg", "description": "Cultural district"}
                        }
                    },
                    "Tel Aviv": {
                        "image": "tel aviv.jpg",
                        "neighbourhoods": {
                            "Herbert Samuel": {"image": "herbertsamuel.jpg", "description": "Luxury waterfront"},
                            "Tzahala": {"image": "tzahala.jpg", "description": "Business district"},
                            "Tzamarot Ayalon": {"image": "TzamarotAyalon.jpg", "description": "Residential area"}
                        }
                    }
                }
            },
            # ===== CANADA =====
            "Canada": {
                "name": "Canada",
                "image": "canada.jpg",
                "cities": {
                    "Toronto": {
                        "image": "toronto.jpg",
                        "neighbourhoods": {
                            "Rosedale": {"image": "rosedale.jpg", "description": "Upscale shopping"},
                            "Forest Hill": {"image": "foresthillsouth.jpg", "description": "Historic residential"},
                            "Bridle Path": {"image": "bridlepath.jpg", "description": "Luxury estates"}
                        }
                    },
                    "Vancouver": {
                        "image": "vancouver.jpg",
                        "neighbourhoods": {
                            "Point Grey": {"image": "pointgrey.jpg", "description": "Beach community"},
                            "West Vancouver": {"image": "westvancouver.jpg", "description": "Village charm"},
                            "Shaughnessy": {"image": "shaughnessy.jpg", "description": "Heritage homes"}
                        }
                    },
                    "Calgary": {
                        "image": "calgary.jpg",
                        "neighbourhoods": {
                            "Upper Mount Royal": {"image": "uppermountroyal.jpg", "description": "Historic elegance"},
                            "Bel-Aire": {"image": "belaire.jpg", "description": "European charm"},
                            "Britannia": {"image": "britannia.jpg", "description": "Bohemian district"}
                        }
                    }
                }
            }
        }
        
        # Create main container
        self.container = tk.Frame(root, bg="#000000")
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        self.show_frame("CountryScreen")
    
    def show_frame(self, frame_name):
        """Show a specific frame"""
        for frame in self.frames.values():
            frame.grid_remove()
        
        if frame_name not in self.frames:
            if frame_name == "CountryScreen":
                frame = CountryScreen(self.container, self)
            elif frame_name == "CityScreen":
                frame = CityScreen(self.container, self)
            elif frame_name == "NeighbourhoodScreen":
                frame = NeighbourhoodScreen(self.container, self)
            elif frame_name == "ResultScreen":
                frame = ResultScreen(self.container, self)
            
            self.frames[frame_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.frames[frame_name].grid()
        self.frames[frame_name].refresh()
    
    def load_image(self, image_path, width=600, height=300):
        """
        Load an image file and resize it for display.
        
        Args:
            image_path: Path to the image file (e.g., "assets/usa.jpg")
            width: Desired width of the image
            height: Desired height of the image
            
        Returns:
            PhotoImage object if successful, None if file not found
        """
        try:
            # Get the directory of the script
            script_dir = os.path.dirname(os.path.abspath(__file__))
            full_image_path = os.path.join(script_dir, image_path)
            
            # Check if file exists
            if not os.path.exists(full_image_path):
                print(f"Image not found: {full_image_path}")
                return None
            
            # Open the image using PIL
            img = Image.open(full_image_path)
            
            # Resize the image to fit nicely in the window
            img = img.resize((width, height), Image.Resampling.LANCZOS)
            
            # Convert PIL image to PhotoImage (Tkinter format)
            photo = ImageTk.PhotoImage(img)
            
            return photo
        except Exception as e:
            print(f"Error loading image {full_image_path}: {e}")
            return None


class CountryScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#000000")
        self.controller = controller
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self, text="Dream Life Simulator",
            font=("Helvetica", 28, "bold"),
            bg="#000000", fg="#ecf0f1"
        )
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(
            self, text="Choose Your Destination Country",
            font=("Helvetica", 16),
            bg="#000000", fg="#bdc3c7"
        )
        subtitle_label.pack(pady=10)
        
        # Container for buttons
        button_frame = tk.Frame(self, bg="#000000")
        button_frame.pack(pady=40)
        
        countries = list(self.controller.game_data.keys())
        
        # Use grid layout: 4 countries in first row, 3 in second row
        for index, country in enumerate(countries):
            btn = tk.Button(
                button_frame,
                text=f"🌍 {country}",
                font=("Helvetica", 12, "bold"),
                bg="#3498db", fg="white",
                width=16, height=2,
                command=lambda c=country: self.select_country(c),
                activebackground="#2980b9",
                cursor="hand2"
            )
            row = 0 if index < 4 else 1
            col = index if index < 4 else index - 4
            btn.grid(row=row, column=col, padx=10, pady=10)
    
    def select_country(self, country):
        self.controller.selected_country = country
        self.controller.frames.pop("CityScreen", None)
        self.controller.show_frame("CityScreen")
    
    def refresh(self):
        pass


class CityScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#000000")
        self.controller = controller
        self.setup_ui()
    
    def setup_ui(self):
        # Back Button
        back_btn = tk.Button(
            self, text="← Back",
            font=("Helvetica", 10),
            bg="#e74c3c", fg="white",
            command=self.go_back,
            cursor="hand2"
        )
        back_btn.pack(anchor="nw", padx=10, pady=5)
        
        # Title
        country = self.controller.selected_country
        title_label = tk.Label(
            self, text=f"Select a City in {country}",
            font=("Helvetica", 20, "bold"),
            bg="#000000", fg="#ecf0f1"
        )
        title_label.pack(pady=10)
        
        # Display country image (bigger)
        image_path = self.controller.game_data[country]["image"]
        photo = self.controller.load_image(image_path, width=800, height=350)
        
        if photo:
            # If image loaded successfully, show it
            image_label = tk.Label(self, image=photo, bg="#000000")
            image_label.image = photo  # Keep a reference to prevent garbage collection
            image_label.pack(pady=10)
        else:
            # If image not found, show placeholder
            image_label = tk.Label(
                self, text=f"[{country} Image]",
                font=("Helvetica", 9),
                bg="#34495e", fg="#95a5a6",
                width=60, height=4
            )
            image_label.pack(pady=10)
        
        # Container for city buttons (centered, slightly above bottom)
        button_frame = tk.Frame(self, bg="#000000")
        button_frame.place(relx=0.5, rely=0.85, anchor="center")
        
        cities = list(self.controller.game_data[country]["cities"].keys())
        
        for city in cities:
            btn = tk.Button(
                button_frame,
                text=f"🏙️  {city}",
                font=("Helvetica", 11, "bold"),
                bg="#2ecc71", fg="white",
                width=20, height=2,
                command=lambda c=city: self.select_city(c),
                activebackground="#27ae60",
                cursor="hand2"
            )
            btn.pack(side="left", padx=10, pady=5)
    
    def select_city(self, city):
        self.controller.selected_city = city
        self.controller.frames.pop("NeighbourhoodScreen", None)
        self.controller.show_frame("NeighbourhoodScreen")
    
    def go_back(self):
        self.controller.selected_country = None
        self.controller.frames.pop("CityScreen", None)
        self.controller.show_frame("CountryScreen")
    
    def refresh(self):
        pass


class NeighbourhoodScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#000000")
        self.controller = controller
        self.setup_ui()
    
    def setup_ui(self):
        # Back Button
        back_btn = tk.Button(
            self, text="← Back",
            font=("Helvetica", 10),
            bg="#e74c3c", fg="white",
            command=self.go_back,
            cursor="hand2"
        )
        back_btn.pack(anchor="nw", padx=10, pady=5)
        
        # Title
        country = self.controller.selected_country
        city = self.controller.selected_city
        title_label = tk.Label(
            self, text=f"Select a Neighbourhood in {city}",
            font=("Helvetica", 16, "bold"),
            bg="#000000", fg="#ecf0f1"
        )
        title_label.pack(pady=10)
        
        # Display city image (bigger)
        image_path = self.controller.game_data[country]["cities"][city]["image"]
        photo = self.controller.load_image(image_path, width=800, height=350)
        
        if photo:
            # If image loaded successfully, show it
            image_label = tk.Label(self, image=photo, bg="#000000")
            image_label.image = photo  # Keep a reference to prevent garbage collection
            image_label.pack(pady=10)
        else:
            # If image not found, show placeholder
            image_label = tk.Label(
                self, text=f"[{city} Image]",
                font=("Helvetica", 9),
                bg="#34495e", fg="#95a5a6",
                width=60, height=3
            )
            image_label.pack(pady=10)
        
        # Container for neighbourhood buttons (centered, slightly above bottom)
        button_frame = tk.Frame(self, bg="#000000")
        button_frame.place(relx=0.5, rely=0.85, anchor="center")
        
        neighbourhoods = self.controller.game_data[country]["cities"][city]["neighbourhoods"]
        
        for neighbourhood, data in neighbourhoods.items():
            btn = tk.Button(
                button_frame,
                text=f"🏘️  {neighbourhood}\n({data['description']})",
                font=("Helvetica", 10, "bold"),
                bg="#9b59b6", fg="white",
                width=20, height=2,
                command=lambda n=neighbourhood: self.select_neighbourhood(n),
                activebackground="#8e44ad",
                cursor="hand2"
            )
            btn.pack(side="left", padx=10, pady=5)
    
    def select_neighbourhood(self, neighbourhood):
        self.controller.selected_neighbourhood = neighbourhood
        self.controller.frames.pop("ResultScreen", None)
        self.controller.show_frame("ResultScreen")
    
    def go_back(self):
        self.controller.selected_city = None
        self.controller.frames.pop("NeighbourhoodScreen", None)
        self.controller.show_frame("CityScreen")
    
    def refresh(self):
        pass


class ResultScreen(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg="#000000")
        self.controller = controller
        self.setup_ui()
    
    def setup_ui(self):
        # Back Button
        back_btn = tk.Button(
            self, text="← Back",
            font=("Helvetica", 10),
            bg="#e74c3c", fg="white",
            command=self.go_back,
            cursor="hand2"
        )
        back_btn.pack(anchor="nw", padx=10, pady=10)
        
        # Title at top
        title_label = tk.Label(
            self, text="Your Dream Life Location!",
            font=("Helvetica", 26, "bold"),
            bg="#000000", fg="#f1c40f"
        )
        title_label.pack(pady=20)
        
        # Result Display (at top)
        country = self.controller.selected_country
        city = self.controller.selected_city
        neighbourhood = self.controller.selected_neighbourhood
        
        result_text = f"✨ You chose {neighbourhood}, {city}, {country} ✨"
        
        result_label = tk.Label(
            self, text=result_text,
            font=("Helvetica", 16, "bold"),
            bg="#000000", fg="#ecf0f1",
            justify=tk.CENTER
        )
        result_label.pack(pady=10)
        
        # Display neighbourhood image (bigger)
        image_path = self.controller.game_data[country]["cities"][city]["neighbourhoods"][neighbourhood]["image"]
        photo = self.controller.load_image(image_path, width=800, height=400)
        
        if photo:
            # If image loaded successfully, show it
            image_label = tk.Label(self, image=photo, bg="#000000")
            image_label.image = photo  # Keep a reference to prevent garbage collection
            image_label.pack(pady=10)
        else:
            # If image not found, show placeholder
            image_label = tk.Label(
                self, text=f"[{neighbourhood} Image - Add to assets folder]",
                font=("Helvetica", 10),
                bg="#34495e", fg="#95a5a6",
                width=60, height=10
            )
            image_label.pack(pady=10)
        
        # Neighbourhood details
        neighbourhood_data = self.controller.game_data[country]["cities"][city]["neighbourhoods"][neighbourhood]
        
        details_text = f"Description: {neighbourhood_data['description']}"
        details_label = tk.Label(
            self, text=details_text,
            font=("Helvetica", 12),
            bg="#000000", fg="#bdc3c7"
        )
        details_label.pack(pady=10)
        
        # Button container (centered, slightly above bottom)
        button_frame = tk.Frame(self, bg="#000000")
        button_frame.place(relx=0.5, rely=0.92, anchor="center")
        
        # Restart Button
        restart_btn = tk.Button(
            button_frame, text="🔄 Start Over",
            font=("Helvetica", 14, "bold"),
            bg="#27ae60", fg="white",
            width=18, height=2,
            command=self.restart_game,
            activebackground="#1e8449",
            cursor="hand2"
        )
        restart_btn.pack(side="left", padx=20, pady=10)
        
        # Exit Button
        exit_btn = tk.Button(
            button_frame, text="❌ Exit",
            font=("Helvetica", 14, "bold"),
            bg="#c0392b", fg="white",
            width=18, height=2,
            command=self.controller.root.quit,
            activebackground="#922b21",
            cursor="hand2"
        )
        exit_btn.pack(side="left", padx=20, pady=10)
    
    def restart_game(self):
        self.controller.selected_country = None
        self.controller.selected_city = None
        self.controller.selected_neighbourhood = None
        self.controller.frames.clear()
        self.controller.show_frame("CountryScreen")
    
    def go_back(self):
        self.controller.selected_neighbourhood = None
        self.controller.frames.pop("ResultScreen", None)
        self.controller.show_frame("NeighbourhoodScreen")
    
    def refresh(self):
        pass


def main():
    root = tk.Tk()
    app = DreamLifeSimulator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
