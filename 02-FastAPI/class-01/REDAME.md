### For creating pyproject.toml
-- poetry init


### install new pacKage
-- poetry add (package-name)

### install all dependencies listed in pyproject.toml
--poetry install

### verify dependencies
--poetry check

### about project details
-- postry about

### remove any package
-- poetry remove (package-name)


### run python project using poetry 
--poetry run python main.py

### run fastapi project using poetry 
--poetry run uvicorn file_path:app --reload