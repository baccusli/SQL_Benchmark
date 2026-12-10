import csv

def save_results(all_results, filename):
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)

        # Header
        writer.writerow(["Customers", "Products", "Orders", "Query", "Mean", "Median", "Standard Deviation"])

        for experiment in all_results:
            for query, result in experiment["results"].items():
                writer.writerow([
                    experiment["customers"],
                    experiment["products"],
                    experiment["orders"],
                    query,
                    result["mean"],
                    result["median"],
                    result["stdev"]
                ])