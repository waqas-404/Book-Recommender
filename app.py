from flask import Flask,render_template,request
import pickle
import numpy as np

popular_df = pickle.load(open('popular.pkl','rb'))
pt = pickle.load(open('pt.pkl','rb'))
books = pickle.load(open('books.pkl','rb'))
similarity_scores = pickle.load(open('similarity_scores.pkl','rb'))

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html',
                           book_name = list(popular_df['Book-Title'].values),
                           author=list(popular_df['Book-Author'].values),
                           image=list(popular_df['Image-URL-M'].values),
                           votes=list(popular_df['num_ratings'].values),
                           rating=list(popular_df['avg_rating'].values)
                           )
    
@app.route('/recommend', methods=['GET', 'POST'])
def recommend():
    if request.method == 'POST':
        user_input = request.form.get('user_input')
        if not user_input or user_input.strip() == "":
            return render_template("recommend.html", data=None, error="Please enter a book title or author.")

        user_input = user_input.strip()

        # Case-insensitive match
        matches = np.where(pt.index.str.lower() == user_input.lower())[0]
        if len(matches) == 0:
            return render_template("recommend.html", data=None, error="Book not found in database!")

        index = matches[0]
        distances = similarity_scores[index]

        # Get top 5 similar books
        recommended_indices = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

        recommended_books = []
        for i in recommended_indices:
            book_index = i[0]
            recommended_books.append([
                pt.index[book_index],                   
                books['Book-Author'][book_index],       
                books['Image-URL-M'][book_index]        
            ])

        return render_template("recommend.html", data=recommended_books, error=None)

    # GET request — just show the empty form
    return render_template("recommend.html", data=None, error=None)


if __name__ == '__main__':
    app.run(debug=True)