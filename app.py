import matplotlib
matplotlib.use('Agg')
from customtkinter import *
from tkinter import messagebox
from PIL import Image
from pygame import mixer
import course
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg 
from matplotlib.ticker import FuncFormatter

mixer.init()

win = CTk()
win.geometry('500x900')
win.title('Crypto')
win.iconbitmap('open_lesson_01.08.2026/images/bitcico.ico')
win.resizable(False, False)

current_volume = 0.4

Crystal_Skies = mixer.Sound('open_lesson_01.08.2026/music/Crystal_Skies_(Sped_Up).mp3')
Crystal_Skies.set_volume(current_volume)
Crystal_Skies.play(-1)

def change_volume(event):
    global current_volume
    
    if event.keysym == 'Up':
        current_volume += 0.1
    elif event.keysym == 'Down':
        current_volume -= 0.1
        
    current_volume = max(0.0, min(1.0, current_volume))
    Crystal_Skies.set_volume(current_volume)
 
def info_show():
    messagebox.showinfo('Помічник', 'Це програма для перевірки курсу криптовалют! Вибираєш крипту, скільки її маєш і рахуй! Окрім цього ще можна дивитись графіки курсу потрібної криптовалюти під музику! ("↑" , "↓" - Регулує гучність)')   

def switch_event():
    if Switch_dl.get() == 1:
        set_appearance_mode('dark')
        Button.configure(fg_color= "#550DA1", hover_color = "#300632")
        info_button.configure(fg_color = "#620F86", hover_color = "#300632")
        Switch_dl.configure(fg_color = "#670F7B")
        RadioButton.configure(fg_color = "#5A0665", button_hover_color = "#300632", button_color = "#8E22B6", dropdown_fg_color = "#360E39")
        Entry.configure(fg_color = "#5A1577")
        checkbox_usd.configure(fg_color = "#5D366C", hover_color = "#300632")
        Switch_dolar_crypto.configure(fg_color = "#7C10AA")
    elif Switch_dl.get() == 0:
        set_appearance_mode('light')
        Switch_dolar_crypto.configure(text_color = '#ffffff')
        Text_for_crypto.configure(text_color = "#ffffff")
        Switch_dl.configure(text_color = '#ffffff')
        Button.configure(fg_color= "#0E4B05", hover_color = "#08611C")
        info_button.configure(fg_color = "#054115", hover_color = "#08611C")
        Switch_dl.configure(fg_color = "#1C7026")
        RadioButton.configure(fg_color = "#0D4D0C", button_hover_color = "#08611C", button_color = "#08361A", dropdown_fg_color = "#0F5523")
        Entry.configure(fg_color = "green")
        checkbox_usd.configure(fg_color = "#826B6B", hover_color = "#08611C")
        Switch_dolar_crypto.configure(fg_color = "#125D18")
        
def format_crypto_axis(x, pos):
    if x >= 1_000_000:
        return f'{x*1e-6:.2f} млн'
    elif x >= 1_000:
        return f'{x*1e-3:.0f} тис'
    return f'{x:.0f}'

bablo = ''

def count():
    global canvas, bablo
    
    selected_crypto = RadioButton.get()
    amount = Entry.get()
    
    dolar_to_crypto = Switch_dolar_crypto.get()
     
    if not amount:
        Text_for_crypto.configure(text = 'Error! Поле Пусте!')
        return
    
    elif not amount.isdigit():
        Text_for_crypto.configure(text = 'Error! Має бути число!')
        return
    
    amount = int(amount)
    is_dolars = checkbox_usd.get()
    
    if dolar_to_crypto == 1:
        if is_dolars == 1:
            text_bablo.configure(text = 'USD')
        else:
            text_bablo.configure(text = 'ГРН')  
    
    elif dolar_to_crypto == 0:
        if selected_crypto == 'Bitcoin':
            text_bablo.configure(text = 'BTC')
        elif selected_crypto == 'Ethereum':
            text_bablo.configure(text = 'ETHER')
        elif selected_crypto == 'Stablecoin':
            text_bablo.configure(text = 'USDT')
        elif selected_crypto == 'Token':
            text_bablo.configure(text = 'TOKEN')   
    
    ######З КРИПТИ В ГРОШІ!!!!!
    if dolar_to_crypto == 0:
        if selected_crypto == 'Bitcoin':
            if is_dolars == 1:
                Text_for_crypto.configure(text = f'{round((course.bitcoin * amount) / 45, 3)} USD')
            elif is_dolars == 0:
                Text_for_crypto.configure(text = f'{course.bitcoin * amount} грн')
        elif selected_crypto == 'Ethereum':
            if is_dolars == 1:
                Text_for_crypto.configure(text = f'{round((course.ethereum * amount) / 45, 3)} USD')
            elif is_dolars == 0:
                Text_for_crypto.configure(text = f'{course.ethereum * amount} грн')
        elif selected_crypto == 'Stablecoin':
            if is_dolars == 1:
                Text_for_crypto.configure(text = f'{round((course.stablecoin * amount) / 45, 3)} USD')
            elif is_dolars == 0:
                Text_for_crypto.configure(text = f'{course.stablecoin * amount} грн')
        elif selected_crypto == 'Token':
            if is_dolars == 1:
                Text_for_crypto.configure(text = f'{round((course.token * amount) / 45, 3)} USD')
            elif is_dolars == 0:   
                Text_for_crypto.configure(text = f'{round(course.token * amount, 3)} грн')
    
    ##### З ГРОШЕЙ В КРИПТУ!!!!            
    if dolar_to_crypto == 1:
        if selected_crypto == 'Bitcoin':
            if is_dolars == 1:
                Text_for_crypto.configure(text = f'{round((amount / (course.bitcoin / 45)), 3)} BTC')
            elif is_dolars == 0:
                Text_for_crypto.configure(text = f'{round((amount / course.bitcoin), 3)} BTC')
        elif selected_crypto == 'Ethereum':
            if is_dolars == 1:
                Text_for_crypto.configure(text = f'{round((amount / (course.ethereum / 45)), 3)} ETHER')
            elif is_dolars == 0:
                Text_for_crypto.configure(text = f'{round((amount / course.ethereum), 3)} ETHER')
        elif selected_crypto == 'Stablecoin':
            if is_dolars == 1:
                Text_for_crypto.configure(text = f'{round((amount / (course.stablecoin / 45)), 3)} USDT')
            elif is_dolars == 0:
                Text_for_crypto.configure(text = f'{round((amount / course.stablecoin), 3)} USDT')
        elif selected_crypto == 'Token':
            if is_dolars == 1:
                Text_for_crypto.configure(text = f'{round((amount / (course.token / 45)), 3)} TOKEN')
            elif is_dolars == 0:   
                Text_for_crypto.configure(text = f'{round((amount / course.token), 3)} TOKEN')
    
    ax.clear()
    fig.subplots_adjust(left = 0.22)
    ax.grid(True, color = '#222222')
    ax.tick_params(colors = "#ffffff")
    ax.ticklabel_format(style = 'plain', axis = 'y')
    ax.yaxis.set_major_formatter(FuncFormatter(format_crypto_axis))
    
    crypto_history = {
        'Bitcoin': [
            round((course.bitcoin / 45) * 0.95, 2),
            round((course.bitcoin / 45) * 0.97, 2),
            round((course.bitcoin / 45) * 0.96, 2),
            round((course.bitcoin / 45) * 0.98, 2),
            round((course.bitcoin / 45) * 0.99, 2),
            round((course.bitcoin / 45) * 0.98, 2),
            round(course.bitcoin / 45, 2)  
        ],
        'Ethereum': [
            round((course.ethereum / 45) * 0.93, 2),
            round((course.ethereum / 45) * 0.97, 2),
            round((course.ethereum / 45) * 0.95, 2),
            round((course.ethereum / 45) * 0.99, 2),
            round((course.ethereum / 45) * 0.98, 2),
            round((course.ethereum / 45) * 0.97, 2),
            round(course.ethereum / 45, 2)
        ],
        'Stablecoin': [
            round((course.stablecoin / 45) * 1.001, 3),
            round((course.stablecoin / 45) * 0.999, 3),
            round((course.stablecoin / 45), 3),
            round((course.stablecoin / 45) * 1.002, 3),
            round((course.stablecoin / 45), 3),
            round((course.stablecoin / 45), 3),
            round(course.stablecoin / 45, 3)
        ],
        'Token': [
            round((course.token / 45) * 0.97, 2),
            round((course.token / 45) * 0.99, 2),
            round((course.token / 45) * 0.96, 2),
            round((course.token / 45) * 0.98, 2),
            round((course.token / 45) * 1.01, 2),
            round((course.token / 45) * 0.99, 2),
            round(course.token / 45, 2)
        ]
    }
    
    prices_usd = crypto_history[selected_crypto]
    
    if is_dolars == 0:
        prices_to_plot = [p * 45 for p in prices_usd]
        currency_label = 'ГРН'
    else:
        prices_to_plot = prices_usd
        currency_label = 'USD'
        
    days = list(range(1, len(prices_to_plot) + 1))
    
    ax.plot(days, prices_to_plot, marker = 'o', color = '#0E3B05', linewidth = 1)    
    ax.set_title(f'Курс {selected_crypto} ({currency_label})', color = '#ffffff', fontname = 'Segoe UI', fontsize = 12)
    
    canvas.draw()
        
bg_image = CTkImage(
    light_image = Image.open('open_lesson_01.08.2026/images/bitclight.png'),
    dark_image = Image.open('open_lesson_01.08.2026/images/bitcdark.png'),
    size = (500, 900)
)

bg_label = CTkLabel(win, image = bg_image, text = '')
bg_label.place(x = 0, y = 0)

Button = CTkButton(win, 100, 50, 0, 0, fg_color = "#0E4B05", text = 'Порахувати', hover_color = "#042E10", command = count)
Button.place(x = 235, y = 30)

info_button = CTkButton(win, 25, 25, 0, 0, fg_color = "#054115", hover_color = "#08611C", text = '?', command = info_show, bg_color = '#000000')
info_button.place(x = 0, y = 875)

Switch_dl = CTkSwitch(win, 250, 50, 30, 20, fg_color = "#1C7026", text = 'Light / Dark', bg_color = "#000000", command = switch_event, border_width = 0)
Switch_dl.place(x = 390, y = 330)
Switch_dl.select()

RadioButton = CTkOptionMenu(win, 180, 45, fg_color = '#0D4D0C', button_color = "#023503", button_hover_color = "#09610B", values = ['Bitcoin', 'Ethereum', 'Stablecoin', 'Token'], font = ('Segoe UI', 20, 'bold'), corner_radius = 0, bg_color = '#000000', dropdown_fg_color = "#0D3B07", dropdown_text_color = '#ffffff')
RadioButton.place(x = 0, y = 20)

Entry = CTkEntry(win,  100, 50, fg_color = 'green', text_color = '#000000', font = ('Segoe UI', 17, 'bold'), border_width = 0, corner_radius = 0)
Entry.place(x = 380, y = 20)

Text_for_crypto = CTkLabel(win, 300, 50, 0, text = '', fg_color = '#000000', font = ('Segoe UI', 35, 'bold'))
Text_for_crypto.place(x = 80, y = 180)

checkbox_usd = CTkCheckBox(win, 200, 50, 22, 19, 0, 0, fg_color = "#826B6B", font = ('Segoe UI', 13, 'bold'), text = 'Долари', checkmark_color = "#CBD5CE", hover_color = "#CDD1CF")
checkbox_usd.place(x = 390, y = 230)

Switch_dolar_crypto = CTkSwitch(win, 250, 50, 30, 20, fg_color = "#125D18", bg_color = "#000000", font = ('Segoe UI', 13, 'bold'), text = 'Гроші -> Крипта')
Switch_dolar_crypto.place(x = 350, y = 400)
Switch_dolar_crypto.deselect()

text_bablo = CTkLabel(win, 100, 50, fg_color = '#000000', bg_color = '#000000', text_color = '#ffffff', text = bablo, font = ('Segoe UI', 15, 'bold'))
text_bablo.place(x = 380, y = 70)

fig, ax = plt.subplots(figsize = (4.6, 4), dpi = 100)

fig.patch.set_facecolor('#000000')
ax.set_facecolor('#111111')
ax.grid(True, color = '#222222')
ax.tick_params(colors = '#ffffff')

fig.tight_layout()
canvas = FigureCanvasTkAgg(fig, master = win)
graph_widget = canvas.get_tk_widget()

graph_widget.place(x = 30, y = 460, width = 460, height = 400)

win.bind('<Up>', change_volume)
win.bind('<Down>', change_volume)

switch_event()
win.mainloop()