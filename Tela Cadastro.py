from PySimpleGUI import PySimpleGUI as sg

sg.theme('Reddit')
layout = [
    [sg.Text('Usuario'),sg.Input(key='usuario')],
    [sg.Text('Senha'),sg.Input(key='senha', password_char='*')],
    [sg.Checkbox('Salvar dados')],
    [sg.Button('Cadastrar')]
]
janela = sg.Window('Tela de Cadastro', layout)

while True:
    evento, valores = janela.read()
    if evento == sg.WIN_CLOSED:
        break
    if evento == 'Cadastrar':
        if valores ['usuario'] == 'admin' and valores['senha'] == '1234':
            print('Login realizado com sucesso!')
        else:
            print('Usuario ou senha incorretos!')