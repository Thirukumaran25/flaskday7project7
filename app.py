from flask import Flask, request
from flask_restful import Resource, Api, abort
import re

app = Flask(__name__)
api = Api(app)


feedback_store = []
feedback_id = 1


EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'

def is_valid_email(email):
    return re.match(EMAIL_REGEX, email)

class FeedbackResource(Resource):
    def post(self):
        global feedback_id
        data = request.get_json()

        
        if not data:
            abort(400, message="Missing JSON data.")
        
        name = data.get("name")
        email = data.get("email")
        message = data.get("message")

        if not name or not email or not message:
            abort(400, message="Fields 'name', 'email', and 'message' are required.")

        if not is_valid_email(email):
            abort(400, message="Invalid email format.")

        feedback = {
            "id": feedback_id,
            "name": name,
            "email": email,
            "message": message
        }

        feedback_store.append(feedback)
        feedback_id += 1

        return {
            "status": "success",
            "message": f"Thank you, {name}! Your feedback has been received."
        }, 201


api.add_resource(FeedbackResource, "/feedback")

if __name__ == "__main__":
    app.run(debug=True)
