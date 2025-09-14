import os
import csv
import re
import pandas as pd

GEOM_DIR = 'Z-0-geometry'
COUP_FILE = 'SRSH_all_coup.csv'
OUTPUT_FILE = 'final_preprocessing.csv'

# Load coupling data
coup_df = pd.read_csv(COUP_FILE)
# Map angle to column name
angle_to_col = {int(col.split('-')[1]): col for col in coup_df.columns if col.startswith('Z-')}

# For some files, distance may be like 4.00 but in CSV it's 4, so normalize
coup_df['distance'] = coup_df['distance'].astype(float)

# Helper to get coupling by distance and angle
def get_coupling(distance, angle):
    col = angle_to_col.get(int(angle))
    if not col:
        return None
    row = coup_df[coup_df['distance'] == float(distance)]
    if row.empty:
        return None
    return row.iloc[0][col]

def parse_xyz_file(filepath):
    filename = os.path.basename(filepath)
    match = re.match(r'([\d.]+)_di_(\d+)\.xyz', filename)
    if not match:
        return None
    distance, angle = match.groups()
    with open(filepath) as f:
        lines = f.readlines()
    atom_lines = lines[2:14]  # skip first two lines, next 12 lines are atoms
    label_counts = {}
    rows = []
    for line in atom_lines:
        parts = line.split()
        if len(parts) < 4:
            continue
        elem = parts[0]
        label_counts[elem] = label_counts.get(elem, 0) + 1
        atom_label = f"{elem}{label_counts[elem]}"
        x, y, z = parts[1:4]
        coupling = get_coupling(distance, angle)
        rows.append({
            'AtomLabel': atom_label,
            'X': x,
            'Y': y,
            'Z': z,
            'Distance': distance,
            'Coupling': coupling,
            'Angle': angle
        })
    return rows

def main():
    all_rows = []
    for fname in os.listdir(GEOM_DIR):
        if fname.endswith('.xyz'):
            rows = parse_xyz_file(os.path.join(GEOM_DIR, fname))
            if rows:
                all_rows.extend(rows)
    with open(OUTPUT_FILE, 'w', newline='') as csvfile:
        fieldnames = ['AtomLabel', 'X', 'Y', 'Z', 'Distance', 'Coupling', 'Angle']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in all_rows:
            writer.writerow(row)

if __name__ == '__main__':
    main() 