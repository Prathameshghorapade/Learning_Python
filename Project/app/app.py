from fastapi import FastAPI,HTTPException
from app.schemas import PostCreate

app=FastAPI()

@app.get("/hello")
def hello():
    return {"message":"Hello World"}



text_posts={
  1: {"title":"First Post", "content":"My First Post"},
  2: {"title":"Learning Python", "Content":"Python is a powerful programming language used in web development, AI, and automation."},
  3: {"title":"My First Project", "Content":"I created my first project using HTML, CSS, and JavaScript."},
  4: {"title":"Daily Coding", "Content":"Practicing coding every day helps improve programming skills."},
  5: {"title":"Web Development", "Content":"Web development includes frontend and backend technologies."},
  6: {"title":"Database Basics", "Content":"Databases are used to store and manage application data."},
  7: {"title":"API Introduction", "Content":"APIs allow different software systems to communicate with each other."},
  8: {"title":"React Learning", "Content":"React is a JavaScript library used for building user interfaces."},
  9: {"title":"Backend Development", "Content":"Backend development handles server logic and database operations."},
  10: {"title":"Future Goals", "Content":"My goal is to become a skilled full stack developer."}
}
@app.get("/posts")
def all_posts(limit:int=None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts


@app.get("/post/{id}")
def get_Post_By_Post(id:int):

    if id not in text_posts:
        raise HTTPException(status_code=404,detail="Post Not Found")
    return text_posts.get(id)



@app.post("/post")
def create_post(post :PostCreate):
    new_post={"title":post.title,"content":post.content}
    text_posts[max(text_posts.keys())+1]=new_post
    return new_post


@app.delete("/post/{id}")
def delete_post(id :int):
    if id  not in text_posts:
        raise HTTPException(status_code=404,detail="Post Not Found")
    
    deleted_post=text_posts.pop(id)

    return {
        "message":"Post Deleted Successfully",
        "post":delete_post
    }

    

@app.put("/post/{id}")
def update_post(id:int,post:PostCreate):

    if id not in text_posts:
        raise HTTPException(status_code=404,detail="Post is Not Found")

    updated_post={"title":post.title,"content":post.content}

    text_posts[id]=updated_post

    return updated_post  