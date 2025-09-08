# FastAPI-Mongo

Fastapi project + MongoDB

- FastAPI for high-performance web APIs
- OAuth2.0 JWT Authentication for secure user authentication
- MongoDB for flexible, scalable data storage
- Clean Architecture ensuring modular and maintainable code
- MongoDB for flexible, scalable data storage

## Installation

You need to set up a `.env` file

  - Example: `SECRET_KEY="your_secret_key"`

  - Example: `ALGORITHM="HS256"`

  - Example: `ACCESS_TOKEN_EXPIRE_MINUTES=30`

  - Example: `MONGODB_URL="mongodb://localhost:27017/"`

  - Example: `MONGODB_USERNAME="your_username"`

  - Example: `MONGODB_PASSWORD="your_password"`

  - Example: `MONGODB_HOST="localhost:27017"`

  - Example: `MONGO_DATABASE="clean-database"`

  - Example: `MONGO_COLLECTION_USERS="user-collection"`

  - Example: `MONGODB_MAX_CONNECTIONS_COUNT=20`

  - Example: `MONGODB_MIN_CONNECTIONS_COUNT=1`


**Clone the repository**:
    ```
    git clone https://github.com/your-username/your-repo.git
    ```

**Install dependencies**:
    ```
    poetry install
    ```

**Run the application**:
    ```
    poetry run uvicorn api.main:app --reload
    ```

### Installation using docker

**Build and run the containers**:
    ```
    docker-compose up --build
    ```


**Access the application**:
    Open your web browser and go to `http://localhost:8000`.
    
