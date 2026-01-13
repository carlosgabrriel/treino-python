from tkinter import*
from PIL import Image, ImageTk
import speedtest


# cores
co0 = "#f0f3f5"  # Preta
co1 = "#feffff"  # branca
co2 = "#3fb5a3"  # verde
co3 = "#fc766d"  # vermelha / red
co4 = "#1793d4"   # preta / black
co5 = "#000F25"  # Azul / Bblue

# criação da janela 
janela = Tk()
janela.title ("")
janela.geometry('350x200')
janela.configure(background = co1)
janela.resizable(width = False, height = False)

# função velocidade
def vell():
    speed = speedtest.Speedtest()
    download = f"{speed.download()/1_000_000:.2f}"
    upload = f"{speed.upload()/1_000_000:.2f}"

    label_down['text'] = download
    label_up['text'] = upload

# divisão da janela em duas partes 

parte_1 = Frame(janela, width = 350 , height = 60, bg = co5)
parte_1.grid(row = 0, column = 0, pady = 0, padx = 0, sticky = NSEW )

parte_2 = Frame(janela, width = 350 , height = 140, bg = co5)
parte_2.grid(row = 1, column = 0, pady = 3, padx = 0, sticky = NSEW )

# configuração do logo
imagem = Image.open('ishowspeed.png')
imagem = imagem.resize((50,50))
imagem = ImageTk.PhotoImage(imagem)

label_logo = Label(parte_1, height= 60, image=imagem, compound=LEFT, padx=10, anchor='nw', font=('Ivy 16 bold'), bg=co5, fg=co3)
label_logo.place(x = 20, y = 0)

label_name = Label(parte_1,text='speed test' ,padx=10, anchor=NE, font=('Ivy 20 bold'), bg=co5, fg=co0)
label_name.place(x = 75 , y = 15)

'''configuração do corpo'''

# config do download
label_down = Label(parte_2,text='' , anchor=NW, font=('arial 28 bold'), bg=co5, fg=co0)
label_down.place(x = 30 , y = 25)
label_down_mb = Label(parte_2,text='mbps download' , anchor=NW, font=('Ivy 10 bold'), bg=co5, fg=co0)
label_down_mb.place(x = 20 , y = 70)

imagem2 = Image.open('baixo.png')
imagem2 = imagem2.resize((50,50))
imagem2 = ImageTk.PhotoImage(imagem2)

label_logo = Label(parte_2, height= 60, image=imagem2, compound=LEFT, padx=10, anchor='nw', font=('Ivy 16 bold'),bg =co5 , fg=co3)
label_logo.place(x = 125, y = 35)

# configuração do upload
label_up = Label(parte_2,text='' , anchor=NW, font=('arial 28 bold'), bg=co5, fg=co0)
label_up.place(x = 245 , y = 25)
label_up_mb = Label(parte_2,text='mbps upload' , anchor=NW, font=('Ivy 10 bold'), bg=co5, fg=co0)
label_up_mb.place(x = 240 , y = 70)

imagem3 = Image.open('cima.png')
imagem3 = imagem3.resize((50,50))
imagem3 = ImageTk.PhotoImage(imagem3)

label_logo = Label(parte_2, height= 60, image=imagem3, compound=LEFT, padx=10, anchor='nw', font=('Ivy 16 bold'), bg=co5, fg=co3)
label_logo.place(x = 175, y = 25)

# botão de restart
botão_res = Button(parte_2,command=vell,text='Novo teste' , font=('Ivy 10 bold'), relief= RAISED ,overrelief=RIDGE ,bg=co4, fg=co1)
botão_res.place(x = 135 , y = 100)

janela.mainloop()
