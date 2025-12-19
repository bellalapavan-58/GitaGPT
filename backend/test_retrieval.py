from retrieval import retrieve_context

question = "How should I deal with fear and confusion?"
context = retrieve_context(question)

print("QUESTION:")
print(question)
print("\nRETRIEVED CONTEXT:")
print(context)
