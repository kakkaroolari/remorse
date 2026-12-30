class SystemError:
    def __init__(self):
        self.code = 41
        self.status = "AWESOME"
        self.U = "get some"

    def report(self):
        if self.U == "get some":
            print("go celebrate")
        print("SystemError:", self.code)
        print("Request blocked by kakkaroolari Bonk & Clonk")
        print("Government denies knowledge.")
        print("Is this the end, my only friend?")


import sys


# maunulatapani
class NetworkError(Exception):
    """An exception raised when there is a network error."""

    def __init__(self, message):
        self.message = message
        self.traceback = sys.exc_info()[2].tb_frame.f_code.co_names
        self.line_no = sys.exc_info()[2].tb_line


if __name__ == '__main__':
    #m = SystemError().report()
    n = NetworkError("Poo flies to fan")
    raise n


