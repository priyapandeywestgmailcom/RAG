
from rag.graph_store import load_graph, save_graph, knowledge_graph

graph = load_graph()

# Correct faculty specialization relationships
faculty_specializations = {
    "Dr. Rajesh Sharma": "Mechanics",
    "Mr. Ankit Verma": "Modern Physics",
    "Dr. Priya Singh": "Organic Chemistry",
    "Mr. Ravi Gupta": "Physical Chemistry",
    "Dr. Neha Kapoor": "Human Physiology",
    "Dr. Aman Mishra": "Genetics",
    "Mr. Kunal Jain": "Calculus",
}

for faculty, subject in faculty_specializations.items():

    if faculty not in graph:
        print("Missing faculty:", faculty)
        continue

    if subject not in graph:
        graph.add_node(subject, type="Topic")

    graph.add_edge(
        faculty,
        subject,
        relation="TEACHES",
        sources=["Faculty Directory.pdf"],
        evidences=[
            f"{faculty} specializes in {subject}"
        ],
        confidence=0.9,
        evidence_verified=False
    )

    print(f"Added: {faculty} -> {subject}")

# Preserve the existing graph and save corrections
save_graph()

print("\nFaculty graph correction completed.")
print("Total entities:", graph.number_of_nodes())
print("Total relationships:", graph.number_of_edges())
