import pyfiglet
from termcolor import colored

# def print_color_figlet(sentence: str, color: str = "yellow", backColor:str = "black") -> None:
#     """
#     입력된 문자열을 pyfiglet 으로 바꾸고 색을 입혀 출력합니다.
#     매개변수: sentence (str), color (str), backColor (str)
#     반환: None — 출력만 수행
#     """
#     #출력/색 입히기/입력된 문자열 pyfiglet          / 색상   /배경색상
#     print(colored(pyfiglet.figlet_format(sentence), color, "on_"+backColor))

# print_color_figlet("john", "yellow", "magenta")
# print_color_figlet("john")




def color_figlet(sentence: str, color: str = "yellow", backColor:str = "black") -> None:
    """
    입력된 문자열을 pyfiglet 으로 바꾸고 색을 입혀 출력합니다.
    매개변수: sentence (str), color (str), backColor (str)
    반환: None — 출력만 수행
    """
    #출력/색 입히기/입력된 문자열 pyfiglet          / 색상   /배경색상
    return colored(pyfiglet.figlet_format(sentence), color, "on_"+backColor)

print(color_figlet("john"))