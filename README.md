
### Setup for jenkins

```pip install poetry```
```poetry new pybasics```

### Add new dependency

```poetry add httpx@0.28.1```

### Build and create .whl file

```poetry build```

### Run single class by poetry

```poetry run python src/collect/main.py```

### Create build and zip artifact for AWS lambda deployment

```
poetry build

poetry install

poetry self add poetry-plugin-export

mkdir -p build/package

poetry export -f requirements.txt --output build/requirements.txt --without-hashes

pip install -r build/requirements.txt -t build/package

cp -r src/* build/package/

cd build/package

zip -r ../pybasics.zip .
```