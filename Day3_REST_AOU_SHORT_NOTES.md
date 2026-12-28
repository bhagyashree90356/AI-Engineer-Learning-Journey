Day 3 – REST API Short Notes

1. What is an API?

API stands for Application Programming Interface.

- It allows two applications to communicate.
- It acts as a bridge between software applications.
- Example: A weather application gets weather information from a weather API.

2. What is REST?

REST stands for Representational State Transfer.

- REST is an architectural style for building web services.
- REST APIs commonly communicate using HTTP.
- They exchange data, often in JSON format.

3. What is an HTTP Request?

An HTTP request is a message sent by a client to a server to get or send information.

Example: A Python program requests user information from a server.

4. HTTP Methods

Method| Meaning
GET| Retrieve data
POST| Create or send data
PUT| Replace existing data
PATCH| Partially update data
DELETE| Delete data

5. What is JSON?

JSON stands for JavaScript Object Notation.

- A lightweight data exchange format.
- Easy for humans to read.
- Commonly used in APIs.

Example:

{
  "name": "Shree",
  "skill": "Python",
  "goal": "AI Engineer"
}

6. What is an HTTP Status Code?

Status codes tell us the result of an API request.

Code| Meaning
200| OK – Request successful
201| Created – Resource created
400| Bad Request
401| Unauthorized
403| Forbidden
404| Not Found
500| Internal Server Error

7. What is the Client and Server?

- Client: Application that sends a request.
- Server: Application that receives the request and sends a response.

Example:
Python program = Client
API server = Server

8. Python Requests Library

The "requests" library helps Python communicate with web APIs.

Install:

pip install requests

Example:

import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url, timeout=10)

print(response.status_code)
print(response.json())

Important methods and attributes:

- "requests.get()" – Send GET request.
- "requests.post()" – Send POST request.
- "response.status_code" – Get HTTP status code.
- "response.json()" – Convert JSON response into Python data.
- "response.text" – Get response as text.
- "response.headers" – Get response headers.

9. What is an API Endpoint?

An endpoint is a specific URL where an API resource can be accessed.

Example:

https://api.example.com/users

10. What is API Authentication?

Authentication verifies the identity of a user or application before allowing access to protected API resources.

Common methods:

- API Key
- Bearer Token
- OAuth 2.0


11. Important API Terms

- URL: Address of a resource.
- Header: Additional information sent with a request.
- Request Body: Data sent to the server.
- Response: Data returned by the server.
- Query Parameters: Extra information added to a URL to filter or control results.
- Timeout: Maximum time to wait for a response.

12. REST API Advantages

1. Easy communication between applications.
2. Supports multiple programming languages.
3. Commonly uses lightweight JSON.
4. Useful for web and mobile applications.
5. Helps integrate AI models into applications.

13. Connection to AI Engineering

REST APIs are useful for:

- Integrating OpenAI APIs.
- Building AI chatbots.
- Connecting frontend and backend.
- Creating AI-powered applications.
- Developing AI services using FastAPI.

14. Interview Questions

Q1. What is an API?
An API allows two software applications to communicate with each other.

Q2. What is REST API?
REST API is a web service communication approach that commonly uses HTTP methods.

Q3. What is JSON?
JSON is a lightweight format used to exchange data between applications.

Q4. Difference between GET and POST?
GET retrieves data, while POST sends data to create a resource or perform an operation.

Q5. What is an HTTP status code?
It indicates the result of an HTTP request.

Q6. What is the requests library?
It is a Python library used to send HTTP requests.

Q7. What is an API endpoint?
It is a specific URL used to access an API resource.

---

Day 3 Learning Summary

Today I learned REST API fundamentals, HTTP methods, JSON, status codes, API endpoints, and how to access an API using Python.
