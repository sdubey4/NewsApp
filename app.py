from flask import Flask, request , render_template
import requests

app= Flask(__name__)

API_KEY = "0c99d1946e654876bdd4aa35ccf89278"

@app.route("/", methods=["GET"])
def index():
    search_query = request.args.get('q')
    category = request.args.get('category','general')

    articles=[]
    error_message = None

    try:
        if search_query:
            url = f"https://newsapi.org/v2/everything?q={search_query}&apiKey={API_KEY}&language=en"
        else:
            url = f"https://newsapi.org/v2/top-headlines?country=us&category={category}&apiKey={API_KEY}&language=en"
        response = requests.get(url)
        data = response.json()
        
        if data.get("status") == "ok":
            articles = [article for article in data.get("articles", []) if article.get("title") and article.get("title")!='[Removed]']
        else:
            error_message = data.get("message", "An error occurred while fetching news.")

    except Exception as e:
        error_message = "A network error occured"

    return render_template("index.html", articles=articles, error_message=error_message, search_query=search_query, category=category)




if __name__=="__main__":
    app.run(debug=True)

 
