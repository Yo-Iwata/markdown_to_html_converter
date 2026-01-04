import sys
import os
import importlib.util
import markdown

def is_package_installed(package_name):
    # 指定されたパッケージがインストールされているかを確認
    package_spec = importlib.util.find_spec(package_name)
    return package_spec is not None

if not is_package_installed('markdown'):
    print("markdownパッケージはインストールされていません。")
    print("hint: pip install markdown")
    exit()

argv = sys.argv
argv_num = len(sys.argv)-1

if argv_num < 1:
    print("引数にコマンドを指定してください！")
    print("入力例：markdown inputMdPath outputHTMLPath")
    exit()

command_str = argv[1]
def checkCommnadValidation(commandStr):
    neededCommandStr = 'markdown'
    neededArgNum = 3
    if commandStr == neededCommandStr:
        if argv_num == neededArgNum:
            return
        else:
            print(f"指定されたコマンド {commandStr} は {neededArgNum}個の引数を指定する必要があります。")
            exit()        
    
    print(f"指定されたコマンド {commandStr} は見つかりませんでした。")
    print(f"コマンドは {neededCommandStr}を指定してください")
    exit()

checkCommnadValidation(command_str)

def checkFileValidation(filepath):
    if not os.path.isfile(filepath):
        print(f"指定したファイル {filepath} は存在しません！")
        exit()

def convert():
    filepath_in = argv[2]
    checkFileValidation(filepath_in)

    defaultOutPutPath = './index.html'
    filepath_out = argv[3]
    if not os.path.isfile(filepath_out):
        filepath_out = defaultOutPutPath

    contens = ''

    with open(filepath_in) as input_file:
        contens = input_file.read()

    md = markdown.Markdown(extensions=['tables'])
    with open(filepath_out, 'w') as output_file:
        html = md.convert(contens)
        output_file.write(html)

    print(f"{filepath_out} をHTMLに変換しました！")

convert()

    