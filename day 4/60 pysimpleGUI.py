import PySimpleGUI as sg 

layout = [[sg.Button('klik Saya')]]

window = sg.Window('Contoh Progam PySimpleGUI', layout)

while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSED:
        break
    elif event == 'klik Saya':
        print("Tombol diklik")

window.close()