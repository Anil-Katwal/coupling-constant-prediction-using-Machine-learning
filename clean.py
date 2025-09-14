# Clean trailing commas from each line of the CSV
input_file = "SRSH_coup.csv"
output_file = "SRSH_coup_cleaned.csv"

with open(input_file, "r") as infile, open(output_file, "w") as outfile:
    for line in infile:
        # Strip newline, split by comma, remove empty strings from end
        parts = line.rstrip().split(",")
        while parts and parts[-1] == "":
            parts.pop()
        # Write cleaned line
        outfile.write(",".join(parts) + "\n")

print("Trailing commas removed. Cleaned file saved as:", output_file)
