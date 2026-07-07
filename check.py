import pickle

similarity_scores = pickle.load(open('similarity_scores.pkl','rb'))

print(type(similarity_scores))
print(similarity_scores.shape)