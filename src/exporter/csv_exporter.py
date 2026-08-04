import csv


def export_csv(parsed_packets, filename):

    if not parsed_packets:
        return

    fieldnames = parsed_packets[0].keys()

    with open(filename, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(parsed_packets)