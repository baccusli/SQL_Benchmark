import sqlite3

def generate_data(
        num_customers,
        num_products,
        num_orders,
        seed
):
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
        "Cambridge", "New York", "Pittsburgh", "Raleigh", "Durham", "Boulder", 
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

