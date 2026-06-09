#game of life
import tkinter as tk
from tkinter import filedialog
fr=open("glider-gun.txt","r")
height=int(fr.readline().strip())
width=int(fr.readline().strip())

cell_size=20

dish1=[]
dish2=[]

generation=1

#zoznam v zozname
def create_dishes(height,width):
    global dish1,dish2
    #idem spravit tem prazdny
    for i in range(height):
        dish2.append([0]*width)
        dish1.append([0] * width)
    #dish1=dish2 nefunguje lebo su to smerniky, preco sa dozviem neskor

    y=0
    x=0
    #prechadzam subor riadok za riadkom
    for riadok in fr:
        x=0
        for znak in riadok.strip():
            if znak!="-":
                dish1[y][x] = 1
            x+=1
        y+=1

def get_neighbours(dish,x,y):
    neighbours=0
    if x>0 and y>0 and dish[y-1][x-1]==1:
        neighbours+=1
    if y>0 and dish[y-1][x]==1:
        neighbours+=1
    if y>0 and x<width-1 and dish[y-1][x+1]==1:
        neighbours+=1
    if x>0 and dish[y][x-1]==1:
        neighbours+=1
    if x<width-1 and dish[y][x+1]==1:
        neighbours+=1
    if y<height-1 and x>0 and dish[y+1][x-1]==1:
        neighbours+=1
    if y<height-1 and dish[y+1][x]==1:
        neighbours+=1
    if y<height-1 and x<width-1 and dish[y+1][x+1]==1:
        neighbours+=1
    return neighbours

def copy_dishes(source,destination):
    for y in range(height):
        for x in range(width):
            neighbours = get_neighbours(source, x, y)
            if source[y][x]==1:
                if neighbours < 2:
                    destination[y][x]=0
                if neighbours in (2,3):
                    destination[y][x]=1
                if neighbours > 3:
                    destination[y][x]=0
            else:
                if neighbours==3:
                    destination[y][x]=1

def create_grid():
    global height
    global width
    global cell_size
    for x in range(width):
        canvas.create_line(x*cell_size,0,x*cell_size,height*cell_size,fill="gray")
    for y in range(height):
        canvas.create_line(0,y*cell_size,width*cell_size,y*cell_size,fill="gray")

def paint_dish(dish):
    for y in range(height):
        for x in range(width):
            if dish[y][x]==1:
                canvas.create_rectangle(x*cell_size,y*cell_size,(x+1)*cell_size,(y+1)*cell_size,fill="darkblue")

def sterilized(dish):
    for y in range(height):
        for x in range(width):
            dish[y][x]=0

def life():
    global generation
    canvas.delete("all")
    create_grid()
    if generation%2==1:
        sterilized(dish2)
        copy_dishes(dish1,dish2)
        paint_dish(dish2)
    else:
        sterilized(dish1)
        copy_dishes(dish2,dish1)
        paint_dish(dish1)
    generation+=1
    canvas.after(50,life)

def open_file():
    global fr,height,width

    filepath = filedialog.askopenfilename(
    title="Select a File",
    initialdir="./",
    filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
    )

    print(filepath)
    fr=open(filepath,"r")

    height=int(fr.readline().strip())
    width=int(fr.readline().strip())

    create_dishes(height,width)
    paint_dish(dish1)
    life()

def add_cell(event):
    global dish1
    x=event.x // cell_size
    y=event.y // cell_size
    dish1[y][x]=1
    cellx=x*cell_size
    celly=y*cell_size
    canvas.create_rectangle(cellx,celly,cellx+cell_size,celly+cell_size,fill="darkblue")

win=tk.Tk()
win.title("Game of Life")
canvas=tk.Canvas(win,width=width*cell_size,height=height*cell_size)
canvas.pack()
my_frame=tk.Frame(win)
my_frame.pack(pady=10)
button1=tk.Button(my_frame,text="Nacitaj subor", command=open_file, width=15)
button1.grid(row=0,column=0,padx=10)
button2=tk.Button(my_frame,text="Zacni",command=life, width=15)
button2.grid(row=0,column=1,padx=10)
create_grid()
create_dishes(height,width)
sterilized(dish1)
sterilized(dish2)
canvas.bind("<Button-1>",add_cell)

win.mainloop()

#ako funguje grid sa da najst pekne na yt