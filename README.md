## stock_service

### Install app

1. Copy [.env.example](.env.example) to [.env](.env) and set variables.
2. Run:  


    poetry install

    docker-compose up -d

    PYTHONPATH=src poetry run alembic upgrade head

### Run app

     docker-compose up -d

     PYTHONPATH=src poetry run uvicorn src.main:app --port 8000 --reload

### Build and run app in docker
Build

     docker build -t stock_service .
Run first time and create container

     docker run -v src:/src --name stock_service -p 8000:8000 --net=host stock_service

Start existing container

    docker start stock_service -a 



### Migrations
#### Apply migration

    PYTHONPATH=src poetry run alembic upgrade head

#### Generate migration

    PYTHONPATH=src poetry run alembic revision --autogenerate -m ""

#### Downgrade migration

    PYTHONPATH=src poetry run alembic downgrade -1

### pyproject.toml sort:

    `poetry run toml-sort pyproject.toml --all --in-place`

### Pre-commit for fixing code-style on every commit
    
    poetry run pre-commit install

