from ai_engine import generate_questions

sample_notes = """
Machine Learning is a branch of Artificial Intelligence.
Supervised learning uses labelled data.
Unsupervised learning identifies patterns
in unlabelled data.
Reinforcement learning uses rewards
and penalties to train an agent.
"""

topic = "Supervised Learning"

print("Generating understanding-based questions...\n")

questions = generate_questions(sample_notes, topic)

print("AI Practice Questions:")
print(questions)