def bioomics_ai(question):
    q = question.lower()

    # basic rule-based responses
    if "rna" in q:
        answer = """Simple explanation:
RNA-seq is a way to find out which genes are active in a cell.

Technical explanation:
RNA sequencing measures gene expression by sequencing RNA and checking how much of each transcript is present.

Real-world use:
It is commonly used in cancer research to understand which genes are turned on or off.

Analogy:
It’s like seeing which recipes are being used the most in a kitchen."""

    elif "pca" in q:
        answer = """Simple explanation:
PCA helps simplify large datasets so they are easier to understand.

Technical explanation:
Principal Component Analysis reduces dimensions by converting variables into a smaller set of components.

Real-world use:
In RNA-seq, PCA is used to compare samples and find patterns.

Analogy:
It’s like summarizing a long book into key ideas."""

    elif "omics" in q:
        answer = """Simple explanation:
Omics refers to different ways of studying biological systems, like genes, proteins, and metabolites.

Technical explanation:
Different types of omics include genomics (DNA), transcriptomics (RNA), proteomics (proteins), and metabolomics (metabolites), each focusing on a different layer of biological information.

Real-world use:
These are used in disease research, drug discovery, and personalized medicine.

Analogy:
Think of it like studying a system at different levels — like looking at ingredients, recipes, and final dishes in cooking."""

    else:
        answer = """Simple explanation:
This is a bioinformatics concept.

Technical explanation:
More detailed explanation would normally be generated using an AI model.

Real-world use:
Used in biological and healthcare data analysis.

Analogy:
Think of it as a tool that helps make sense of complex biological information."""

    return answer


# main loop to run the assistant
while True:
    user_input = input("\nAsk something (or type 'exit'): ")

    if user_input.lower() == "exit":
        print("Exiting BioOmicsAI...")
        break

    result = bioomics_ai(user_input)

    print("\n--- BioOmicsAI Answer ---")
    print(result)