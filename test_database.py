from database import create_database, save_score, get_weak_topics

create_database()

save_score("Supervised Learning", 9)
save_score("Unsupervised Learning", 4)
save_score("Reinforcement Learning", 5)

print("Weak Topics:")
print(get_weak_topics())