import pyfiglet

def print_figlet(sentence: str) -> None:
    """
    입력된 문자열을 pyfiglet 형식으로 출력합니다.
    매개변수: sentence (str)
    반환: None — 출력만 수행
    """
    print(pyfiglet.figlet_format(sentence))

print_figlet("Hello")
# print_figlet("GOOD")
# print_figlet("SKT")
# print_figlet("Happy")
#  _   _      _ _       
# | | | | ___| | | ___  
# | |_| |/ _ \ | |/ _ \ 
# |  _  |  __/ | | (_) |
# |_| |_|\___|_|_|\___/ 