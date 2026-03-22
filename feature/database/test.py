import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from feature.database.create_tables import create_tables
from feature.database.insert_data import add_child

# Create tables first
create_tables()

# Then insert data
add_child("Rahul", "2025-01-12", "Male", "Suresh", "9876543210", "Coimbatore")

print("Data inserted successfully!")