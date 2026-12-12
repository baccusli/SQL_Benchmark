import matplotlib.pyplot as plt

where_times = [0.025446200015721843, 0.1220629332237877, 1.545047999752569, 3.0259762667507553]
group_by_times = [0.1779983330682929, 1.7838572997182685, 16.73772983303934, 119.2041295330758]
join_times = [2.68522293335991, 27.194877033374116, 301.29385373341694, 1684.1114418669652]

def create_plot(query, times):
    database_sizes = [
        "Small",
        "Medium",
        "Large",
        "Very large"
    ]

    plt.plot(database_sizes, times, linewidth = 2.0)

    plt.title(f"Execution times of the {query} query")
    plt.xlabel("Database size")
    plt.ylabel("Execution times (ms)")

    plt.grid(True, linestyle = "--", alpha = 0.5)

    plt.tight_layout()

    filename = query.lower().replace(" ", "_")
    plt.savefig(f"{query}.png", dpi = 300)

    plt.close()

create_plot("WHERE", where_times)
create_plot("GROUP BY", group_by_times)
create_plot("JOIN", join_times)

database_sizes = [
    "Small",
    "Medium",
    "Large",
    "Very large"
]

plt.plot(database_sizes, where_times, label = "WHERE", linewidth = 2.0)
plt.plot(database_sizes, group_by_times, label = "GROUP BY", linewidth = 2.0)
plt.plot(database_sizes, join_times, label = "JOIN", linewidth = 2.0)

plt.title("Comparison of all query execution times")
plt.xlabel("Database size")
plt.ylabel("Execution times (ms)")

plt.legend()
plt.grid(True, linestyle = "--", alpha = 0.5)
plt.tight_layout()

plt.savefig("comparison.png", dpi = 300)
plt.close()