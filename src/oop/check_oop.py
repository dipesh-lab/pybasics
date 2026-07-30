from models import Lambda, PyLambda, JavaLambda

if __name__ == "__main__":
    jl: Lambda = JavaLambda()
    pl: Lambda = PyLambda()

    print(isinstance(jl, PyLambda).__eq__(False))
    print(isinstance(pl, JavaLambda).__eq__(True))

    print(isinstance("Java", (int)))
