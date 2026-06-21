import requests

from api.routes import BASE_URL
from api.base_api_client import BaseApiClient
from api.endpoints import USERS,POSTS,COMMENTS,TODOS

class JsonPlaceholderClient(BaseApiClient):
    #Users
    def get_user(self, user_id):
       return self.get(f"{USERS}/{user_id}")
    
    def get_users(self):
        return self.get(USERS)

    def create_user(self, payload):
        return self.post(USERS, json=payload)

    def update_user(self, user_id, payload):
        return self.put(f"{USERS}/{user_id}", json=payload)

    def patch_user(self, user_id, payload):
        return self.patch(f"{USERS}/{user_id}",
                              json=payload)
    def delete_user(self,user_id):
        return self.delete(f"{USERS}/{user_id}")
    
    #Posts
    def get_post(self,post_id):
        return self.get(f"{POSTS}/{post_id}")
    def get_posts(self):
        return self.get(POSTS)
    def create_post(self,payload):
        return self.post(f"{POSTS}",
                         json=payload)
    def update_post(self,post_id,payload):
        return self.put(f"{POSTS}/{post_id}",
                        json=payload)
    def patch_post(self,post_id,payload):
        return self.patch(f"{POSTS}/{post_id}",
                          json=payload)
        
    def delete_post(self,post_id):
        return self.delete(f"{POSTS}/{post_id}")

    #Comments
    def get_comment(self,comment_id):
        return self.get(f"{COMMENTS}/{comment_id}")
    def get_comments(self):
        return self.get(COMMENTS)
    def create_comment(self,payload):
        return self.post(f"{COMMENTS}",
                         json=payload)
    def update_comment(self,comment_id,payload):
        return self.put(f"{COMMENTS}/{comment_id}",
                        json=payload)
    def patch_comment(self,comment_id,payload):
        return self.patch(f"{COMMENTS}/{comment_id}",
                          json=payload)
    def delete_comment(self,comment_id):
       return self.delete(f"{COMMENTS}/{comment_id}")

    #TODOS
    def get_todo(self,todo_id):
        return self.get(f"{TODOS}/{todo_id}")
    def get_todos(self):
        return self.get(TODOS)
    def create_todo(self,payload):
        return self.post(f"{TODOS}",
                         json=payload)
    def update_todo(self,todo_id,payload):
        return self.put(f"{TODOS}/{todo_id}",
                        json=payload)
    def patch_todo(self,todo_id,payload):
        return self.patch(f"{TODOS}/{todo_id}",
                          json=payload)
    def delete_todo(self,todo_id):
       return self.delete(f"{TODOS}/{todo_id}")

        