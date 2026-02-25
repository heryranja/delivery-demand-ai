def ask_llm(question, data):
    question = question.lower()
    if "thinkpad" in question:
        result = data[data["Product"].str.contains("ThinkPad", case=False)]
    elif "aaa" in question:
        result = data[data["Product"].str.contains("AAA", case=False)]
    else:
        return "Produit non reconnu."
    if result.empty:
        return "Aucune donnée trouvée pour ce produit."
    demand = result.groupby("zone")["Quantity Ordered"].sum()
    if demand.empty:
        return "Pas assez de données."
    top_zone = demand.idxmax()
    return f"La plus forte demande est à : {top_zone}"