# ==================================== Customer Data ====================================
    
FIRST_NAMES = [
    "Ada", "Adele", "Alan", "Alonzo", "Andrej", "Andrew", "Anita", "Bjarne", 
    "Bill", "Baccus", "Brendan", "Brian", "Butler", "Carl", "Charles", "Claude", 
    "Cliff", "Daphne", "David", "Dennis", "Donald", "Dorothy", "Douglas", "Edgar", 
    "Edsger", "Edward", "Eleanor", "Elizabeth", "Evelyn", "Fei-Fei", "Frances", 
    "Fred", "Gary", "Gene", "Geoffrey", "George", "Grace", "Guido", "Haskell", 
    "Hedy", "Herbert", "Herman", "Ida", "Ivan", "James", "Jean", "Jeffrey", 
    "John", "Joy", "Judea", "Kathleen", "Katherine", "Ken", "Kenneth", "Konrad", 
    "Kristen", "Kurt", "Larry", "Leslie", "Linus", "Lois", "Lynn", "Margaret", 
    "Marissa", "Martin", "Marvin", "Mary", "Maurice", "Max", "Michael", "Niklaus", 
    "Noam", "Norbert", "Ole-Johan", "Paul", "Peter", "Radia", "Rasmus", "Ray", 
    "Richard", "Rob", "Robert", "Robin", "Ronald", "Sergey", "Seymour", "Shafi", 
    "Sister", "Sophie", "Stephen", "Steve", "Steven", "Tim", "Tony", "Vint", 
    "Whitfield", "William", "Woz", "Yann", "Yukihiro"
]

LAST_NAMES = [
    "Abelson", "Adleman", "Aho", "Allen", "Amdahl", "Atanasoff", "Babbage", 
    "Backus", "Bartik", "Berners-Lee", "Boole", "Borg", "Brooks", "Buolamwini", 
    "Cerf", "Chomsky", "Church", "Clarke", "Codd", "Conway", "Cook", "Conway", 
    "Cray", "Curry", "Dahl", "Dean", "Diffie", "Dijkstra", "Eich", "Engelbart", 
    "Feinler", "Floyd", "Gates", "Goldstine", "Goldwasser", "Gosling", "Granville", 
    "Hamilton", "Hamming", "Hellman", "Hewitt", "Hinton", "Hoare", "Holberton", 
    "Hollerith", "Hopcroft", "Hopper", "Huffman", "Iverson", "Jobs", "Johnson", 
    "Kahn", "Karpathy", "Karp", "Kay", "Keller", "Kemeny", "Kernighan", "Kildall", 
    "Knuth", "Koller", "Lamarr", "Lamport", "Lampson", "LeCun", "Liskov", 
    "Lovelace", "Matsumoto", "McCarthy", "McNulty", "Minsky", "Moore", "Ng", 
    "Nygaard", "Papert", "Perlman", "Pike", "Rhodes", "Ritchie", "Rivest", 
    "Rossum", "Saffo", "Sammet", "Schneier", "Scott", "Shamir", "Shannon", 
    "Simon", "Stallman", "Steele", "Stroustrup", "Sutherland", "Tanenbaum", 
    "Thompson", "Torvalds", "Turing", "Ullman", "Vaughan", "von Neumann", 
    "Wirth", "Wozniak", "Zuse"
]

CITIES = [
    "San Francisco", "San Jose", "Palo Alto", "Mountain View", "Cupertino", 
    "Menlo Park", "Sunnyvale", "Santa Clara", "Redwood City", "Berkeley", 
    "Oakland", "Seattle", "Redmond", "Bellevue", "Austin", "Boston", 
    "California", "New York", "Pittsburgh", "Raleigh", "Durham", "Boulder", 
    "Denver", "Portland", "San Diego", "Los Angeles", "Irvine", "Salt Lake City",

    "Princeton", "Murray Hill", "Holmdel", "Armonk", "Yorktown Heights", 
    "Poughkeepsie", "Ithaca", "Rochester", "Urbana", "Champaign", "Ann Arbor", 
    "Madison", "Minneapolis", "Ames", "Hanover", "Providence", "New Haven", 
    "Philadelphia", "Washington", "Arlington", "Bethesda", "Atlanta", "Houston", 
    "Dallas", "Phoenix", "Albuquerque", "Los Alamos",

    "London", "Bletchley", "Manchester", "Oxford", "Edinburgh", "Bristol", 
    "Berlin", "Munich", "Zurich", "Geneva", "Paris", "Amsterdam", "Eindhoven", 
    "Stockholm", "Oslo", "Copenhagen", "Helsinki", "Dublin", "Vienna", "Prague", 
    "Warsaw", "Tallinn", "Barcelona", "Madrid", "Milan", "Rome",

    "Tokyo", "Osaka", "Kyoto", "Seoul", "Taipei", "Hsinchu", "Beijing", 
    "Shanghai", "Shenzhen", "Hangzhou", "Bangalore", "Hyderabad", "Pune", 
    "Singapore", "Tel Aviv", "Haifa", "Sydney", "Melbourne", "Waterloo", 
    "Toronto", "Montreal", "Vancouver"
]

# ==================================== Product Data ====================================

BRANDS = [
    # PC, Laptop & Workstation Manufacturers
    "Dell", "HP", "Lenovo", "Apple", "Asus", "Acer", "MSI", "Microsoft", 
    "Samsung", "LG", "Toshiba", "Fujitsu", "Sony", "Panasonic", "Alienware", 
    "Framework", "System76", "Razer", "Gigabyte", "Huawei", "Xiaomi", "Dynabook",

    # Peripherals, Gaming & Accessories
    "Logitech", "Corsair", "SteelSeries", "HyperX", "A4Tech", "Roccat", 
    "Mad Catz", "Redragon", "Keychron", "Ducky", "Das Keyboard", "Filco", 
    "Cooler Master", "NZXT", "Thermaltake", "BenQ", "Zowie", "Glorious", 
    "Elgato", "Wacom", "Huion", "XP-Pen", "Trust", "Hama", "Cherry",

    # Storage, Memory & Hardware Components
    "Intel", "AMD", "Nvidia", "Western Digital", "Seagate", "SanDisk", 
    "Kingston", "Crucial", "Micron", "Samsung", "SK Hynix", "Toshiba", 
    "Sabrent", "LaCie", "Synology", "QNAP", "Transcend", "Lexar", "PNY", 
    "EVGA", "Sapphire", "Zotac", "ASRock", "Biostar", "Noctua", "be quiet!",

    # Networking & Enterprise Infrastructure
    "Cisco", "Netgear", "TP-Link", "D-Link", "Linksys", "Ubiquiti", "MikroTik", 
    "Juniper", "Aruba", "Fortinet", "Zyxel", "Belkin", "Google", "Amazon",

    # Audio, Monitors & Power
    "Bose", "Sennheiser", "Jabra", "Audio-Technica", "Shure", "Blue", 
    "Rode", "Anker", "UGREEN", "Baseus", "APC", "CyberPower", "Eaton", 
    "ViewSonic", "AOC", "Philips", "Eizo", "iiyama", "Garmin", "GoPro"
]

PRODUCT_ADJECTIVES = [
    # Portability & Form Factor
    "Portable", "Compact", "Ultra-Slim", "Pocket", "Foldable", "Lightweight", 
    "Micro", "Mini", "Nano", "Modular", "Detachable", "Handheld", "Travel", 
    "Rugged", "Heavy-Duty", "Waterproof", "Dustproof", "Shockproof", "All-Weather",

    # Connectivity & Power
    "Wireless", "Bluetooth", "Wi-Fi 7", "5G", "USB-C", "Thunderbolt", "Solar", 
    "Rechargeable", "Fast-Charging", "Magnetic", "MagSafe", "Cordless", "Dual-Band", 
    "Tri-Band", "Mesh", "Cloud-Connected", "IoT", "Smart", "Autonomous", "Drag Click",

    # Performance & Tier
    "Pro", "Ultra", "Max", "Plus", "Elite", "Prime", "Enterprise", "Studio", 
    "Extreme", "Turbo", "Hyper", "Quantum", "Next-Gen", "Advanced", "Essential", 
    "Core", "Lite", "Air", "Express", "Precision", "Master", "Flagship",

    # Display, Audio & Tech Specs
    "4K", "8K", "OLED", "AMOLED", "Retina", "HDR", "Touchscreen", "Curved", 
    "Ultrawide", "High-Speed", "Low-Latency", "Noise-Canceling", "Hi-Fi", 
    "Spatial", "Stereo", "Acoustic", "Backlit", "RGB", "Mechanical", "Optical", 
    "Laser", "Thermal", "Haptic", "Biometric", "Encrypted", "AI-Powered", 
    "Neural", "Voice-Controlled", "Gesture-Controlled",

    # Design & Ergonomics
    "Ergonomic", "Vertical", "Ambidextrous", "Silent", "Whisper-Quiet", 
    "Fanless", "Liquid-Cooled", "Anodized", "Carbon-Fiber", "Aluminum", 
    "Titanium", "Matte", "Translucent", "Eco-Friendly", "Refurbished"
]

PRODUCT_TYPES = [
    # Computers & Core Systems
    "Laptop", "Ultrabook", "Notebook", "Chromebook", "Workstation", "Desktop", 
    "Mini PC", "Server", "Mainframe", "Single-Board Computer", "Tablet", 
    "E-Reader", "Smart Display", "All-in-One PC", "Thin Client", "Dev Kit",

    # Monitors & Displays
    "Monitor", "Gaming Monitor", "Portable Monitor", "Projector", "Smart TV", 
    "Digital Signage", "VR Headset", "AR Glasses", "Drawing Tablet", "Teleprompter",

    # Input Devices & Peripherals
    "Keyboard", "Mechanical Keyboard", "Keypad", "Mouse", "Trackball", 
    "Trackpad", "Stylus", "Webcam", "Document Scanner", "Barcode Scanner", 
    "Drawing Pen", "Game Controller", "Flight Stick", "Racing Wheel",

    # Storage & Memory
    "SSD", "External Hard Drive", "NVMe Drive", "Flash Drive", "Memory Card", 
    "SD Card", "NAS Drive", "RAID Array", "Tape Drive", "RAM Kit", "Card Reader",

    # Networking & Connectivity
    "Router", "Mesh Router", "Modem", "Network Switch", "Access Point", 
    "Wi-Fi Extender", "Docking Station", "USB Hub", "KVM Switch", "Ethernet Adapter", 
    "Signal Booster", "Firewall Appliance", "Network Card",

    # Audio & Video
    "Headphones", "Earbuds", "Headset", "Microphone", "Condenser Mic", 
    "Soundbar", "Bluetooth Speaker", "Studio Monitors", "Audio Interface", 
    "DAC", "Amplifier", "Capture Card", "Stream Deck", "Ring Light",

    # Power & Charging
    "Power Bank", "Charger", "Wall Charger", "Wireless Charger", "Charging Station", 
    "Power Strip", "Surge Protector", "UPS Battery Backup", "Solar Panel", 
    "GaN Adapter", "Power Supply",

    # Smart Home, Wearables & Gadgets
    "Smartwatch", "Fitness Tracker", "Smart Ring", "Smart Thermostat", 
    "Security Camera", "Smart Lock", "Smart Plug", "Smart Bulb", "Robot Vacuum", 
    "Drone", "3D Printer", "3D Scanner", "Label Maker", "Digital Voice Recorder", 
    "GPS Navigator", "Dash Cam", "Action Camera", "E-Bike Computer", "Soldering Iron"
]

