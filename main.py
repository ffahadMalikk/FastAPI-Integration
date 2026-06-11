


from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def get_data():
    return {'data': {
        'name': 'John Doe',
        'age': 30,
        'city': 'New York'
    }
    }

@app.get("/blog")
def get_blog(limit: int = 10, published: bool = True, sort: Optional[str] = None):

    if published:
        return {'data': f'{limit} published blog posts'
 
        }
    else:
         return {'data': f'{limit} unpublished blog posts'
 
        }


@app.get("/blog/unpublished")
def get_blog_unpublished():
    return {'data': {
       
        'title': 'My First Blog Post',
        'content': 'This is the content of my first blog post.',
        'author': 'John Doe',
        'date': '2024-06-01',
        'status': 'unpublished'
    }
    }

@app.get("/blog/{id}")
def get_blog_post(id: int):
    return {'data': {
        'id': id,
        'title': 'My First Blog Post',
        'content': 'This is the content of my first blog post.',
        'author': 'John Doe',
        'date': '2024-06-01'
    }
    }

@app.get("/blog/{id}/comments")
def get_blog_post_comments(id):
    return {'data': {
        'id': id,
        'comments': [
            {
                'id': 1,
                'author': 'Jane Smith',
                'content': 'Great post!',
                'date': '2024-06-02'
            },
            {
                'id': 2,
                'author': 'Bob Johnson',
                'content': 'Thanks for sharing.',
                'date': '2024-06-03'
            }
        ]
    }
    } 


class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool] = None
    pass
    

# Post Methods
@app.post("/blog")
def create_blog_post(request: Blog):
    return {'data': {
        'id': 1,
        'date': '2024-06-01'
    }
    }
