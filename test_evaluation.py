from ai_engine import evaluate_answer

sample_notes = """
Machine Learning is a branch of Artificial Intelligence.
Supervised learning uses labelled data.
Unsupervised learning identifies patterns
in unlabelled data.
Reinforcement learning uses rewards
and penalties to train an agent.
"""

question = "What is supervised learning?"

student_answer = """
Supervised learning is a type of machine learning
that uses labelled data to train a model.
"""

print("Evaluating student answer...\n")

result = evaluate_answer(
    sample_notes,
    question,
    student_answer
)

print("Evaluation Result:")
print(result)