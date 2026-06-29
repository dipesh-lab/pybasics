import traceback

class AppRuntimeError(Exception):
    def __init__(self, ex: Exception, msg: str = "Only EX argument"):
        self.ex = ex
        super().__init__(msg)


def call():
    try:
        raise AppRuntimeError(Exception("Something went wrong"), "Custom error")
        print('After Exception')
    except Exception as ex:
        print(ex)
    finally:
        print('In finally')

if __name__ == '__main__':
    try:
        #print(f'Divide by zero {100/0}')
        val = int(input("Enter a number: "))
        print(f'Input value ${val}')
        call()
    except Exception as e:
        print(traceback.format_exc())