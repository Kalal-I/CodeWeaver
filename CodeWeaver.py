#importing modules
from customtkinter import *
from tkinter import messagebox
import csv
global tabs_list
import copy
from PIL import Image, ImageTk
import threading
import tkinter as tk
import ast
from pathlib import Path

import time

PROJECT_ROOT = Path(__file__).resolve().parent
PROJECTS_FILE = PROJECT_ROOT / "Projects.txt"
ASSETS_DIR = PROJECT_ROOT
clear_tab_button=0
buttons_list=[]
coding_buttons=[]
tabs_list=[]
scroll_area_frame_list=[]
image_list=[]
content_list=[]                 #do vertical line
ques_list=["Enter the coordinates to place ((x,y), in the order of 25):",
           "Enter number of steps:",
           "Enter number of steps:",
           "Enter number of steps:",
           "Enter number of steps:",
           "Enter the key:",
           "Enter the number of times:",
           "",
           "Enter the coordinates to place ((x,y), in the order of 25):",
           "",
           "",
           "Enter what object:",
           "Enter what object:",
           "Enter what object:"
           ]
global action
global button_size
global start_repeat_for
global start_repeat_forever
global start_obj_touch
global action_stack
global to_do_list
start_repeat_for=0
start_repeat_forever=0
start_obj_touch=0
action=[]
button_size=300
action_stack=[]
to_do_list=[]
depth_count_in_list=0
no_of_dec_of_action_button=0
reducing_action_stack=0



class image_class:
    lst=[]
    removed_img_id=[]
    img_path=[]
    objects=[]
    
    movement_flag=0
    def __init__(self,w,h,x,y,imgpath,canvas):
        self.width=w
        self.height=h
        self.stop=0
        self.initial_x=x
        self.initial_y=y
        self.img_path=imgpath

        self.replace=0
        self.toDestroyWhenHitsObject=[]
        self.should_destroy=[]
        self.imageRestart=0
        
        self.image1 = Image.open(self.img_path)
        self.image1 = self.image1.resize((self.width, self.height))
        self.tk_image = ImageTk.PhotoImage(self.image1)
        self.img_id=canvas.create_image(x, y, image=self.tk_image, anchor="nw")

        image_class.img_path.append(imgpath)
        image_class.lst.append(self.img_id)
        image_class.objects.append(self)
        
    
    def place_img(self,x,y):
        canvas.coords(self.img_id,x,y)

    def todestroy(self,imgObj):
        self.toDestroyWhenHitsObject.append(imgObj.img_id)
        
    def move_smoothly(self,dx, dy, steps=1):
        if self.stop==0:
            for i in range(steps):
                if(self.is_out(dx,dy)):
                    if (self.replace==1):
                        x,y=canvas.coords(self.img_id)
                        if(x==400-self.height or x==0):
                            
                            self.place_img(self.initial_x,self.initial_y)
                        if(y==700-self.width or y==0):
                            self.place_img(self.initial_x,self.initial_y)
                    return
                    
                if(self.collision_checking(dx,dy)==1):
                    flag=0
                    for i in self.toDestroyWhenHitsObject:
                        if(i not in image_class.removed_img_id):
                            if(self.collision_checking(dx,dy,i)==1):
                                image_class.removed_img_id.append(i)
                                image_class.lst.remove(i)
                                self.toDestroyWhenHitsObject.remove(i)
                                #print(self.toDestroyWhenHitsObject)
                                #print("Dadaaaammnn")
                                canvas.delete(i)
                                flag=1
                    
                    for i in self.should_destroy:
                        if(i not in image_class.removed_img_id):
                            #print("world")
                            if(self.collision_checking(dx,dy,i)==1):
                                image_class.removed_img_id.append(self.img_id)
                                image_class.lst.remove(self.img_id)
                                canvas.delete(self.img_id)
                                self.should_destroy.remove(self)
                                #print("hiiiiiyooo")
                                flag=2
                    
                    if(self.imageRestart==1):
                        
                        x,y=canvas.coords(self.img_id)
                        self.place_img(self.initial_x,self.initial_y)
                                
                    if(flag==1):
                        pass
                    else:
                       
                        #print(image_class.lst)
                        #print("hello")
                        return
                canvas.move(self.img_id, dx/steps, dy/steps)
                main_window.update()
                main_window.after(3)
    
    def on_click1(self):
        main_window.bind("<d>", lambda e: self.move_smoothly(25, 0))
        main_window.bind("<a>", lambda e: self.move_smoothly(-25, 0))
        main_window.bind("<w>", lambda e: self.move_smoothly(0, -25))
        main_window.bind("<s>", lambda e: self.move_smoothly(0, 25))

        main_window.bind("<Right>", lambda e: self.move_smoothly(50, 0))  
        main_window.bind("<Left>", lambda e: self.move_smoothly(-50, 0))  
        main_window.bind("<Up>", lambda e: self.move_smoothly(0, -50))    
        main_window.bind("<Down>", lambda e: self.move_smoothly(0, 50))


    def on_click(self,lst,a):
        
        for key in lst:
            if(key.lower()=='d'):
                main_window.bind("<d>", lambda e: self.move_smoothly(a, 0))
            if(key.lower()=='a'):
                main_window.bind("<a>", lambda e: self.move_smoothly(a, 0))
            if(key.lower()=='w'):
                main_window.bind("<w>", lambda e: self.move_smoothly(0, a))
            if(key.lower()=='s'):
                main_window.bind("<s>", lambda e: self.move_smoothly(0, a))
            if(key.lower()=='right'):
                main_window.bind("<Right>", lambda e: self.move_smoothly(a, 0))  
            if(key.lower()=='left'):
                main_window.bind("<Left>", lambda e: self.move_smoothly(a, 0))  
            if(key.lower()=='up'):
                main_window.bind("<Up>", lambda e: self.move_smoothly(0, a))    
            if(key.lower()=='down'):
                main_window.bind("<Down>", lambda e: self.move_smoothly(0, a))


    def is_out(self,dx,dy):
        x, y = canvas.coords(self.img_id)
        if(x<1 and dx<0 or y<1 and dy<0 or x>700-self.width-1 and dx>0 or y>400-self.height-1 and dy>0):
            #print("hellllo",x,y)
            return 1
        return 0

    def get_new_img_id(self):
        return image_class.lst


    
    def reset_when_stopped(self):
        image_class.lst.clear()
        image_class.removed_img_id.clear()
        

        for obj in image_class.objects:
            if(obj.img_id in image_class.should_destroy):
                obj.return_to_initial_position(1,obj.img_id)
            else:
                obj.return_to_initial_position(0)

    def return_to_initial_position(self,a,imgID=0):
        canvas.delete(self.img_id)


        self.tk_image = ImageTk.PhotoImage(Image.open(self.img_path).resize((self.width, self.height)))
        self.img_id = canvas.create_image(self.initial_x, self.initial_y, image=self.tk_image, anchor="nw")
        self.replace=0
        image_class.lst.append(self.img_id)
        if(a==1):
            image_class.should_destroy.remove(imgID)
            image_class.should_destroy.append(self.img_id)
        

    def selfdelete(self,imgObj):
        self.should_destroy.append(imgObj.img_id)
        #print(image_class.should_destroy)
        
    def movement(self,dx,dy,steps=1,step=0):
        if(self.stop==0):
            if (step<steps and self.is_out(dx,dy)==0):
                move_x = dx/steps if dx else 0
                move_y = dy/steps if dy else 0
                
                if(self.collision_checking(move_x,move_y)==0):
                    canvas.move(self.img_id, move_x, move_y)
                    main_window.update()
                    main_window.after(3, lambda: self.movement(dx, dy, steps, step + 1))
                else:
                    flag=0
                    for i in self.toDestroyWhenHitsObject:
                        if(i not in image_class.removed_img_id):
                            if(self.collision_checking(dx,dy,i)==1):
                                image_class.removed_img_id.append(i)
                                image_class.lst.remove(i)
                                self.toDestroyWhenHitsObject.remove(i)
                                #print(self.toDestroyWhenHitsObject)
                                #print("Dadaaaammnn")
                                canvas.delete(i)
                                flag=1
                    for i in self.should_destroy:
                        if(i not in image_class.removed_img_id):
                            print("world")
                            if(self.collision_checking(dx,dy,i)==1):
                                image_class.removed_img_id.append(self.img_id)
                                image_class.lst.remove(self.img_id)
                                canvas.delete(self.img_id)
                                self.should_destroy.remove(i)
                                flag=2
                                #print("hiiiiiyooo")
                    for i in image_class.objects:
                        if(self.collision_checking(dx,dy,i.img_id)==1):
                            if(i.img_id==image_class.lst[0] and i.imageRestart==1):
                                x,y=canvas.coords(i.img_id)
                                i.place_img(i.initial_x,i.initial_y)
                    if(self.imageRestart==1):
                        x,y=canvas.coords(self.img_id)
                        self.place_img(self.initial_x,self.initial_y)
                    if(flag==1):
                        main_window.after(3, lambda: self.movement(dx, dy, steps, step + 1))

                    else:
                        return
            elif(self.is_out(dx,dy)==1 and self.replace==1):
                x,y=canvas.coords(self.img_id)
                
                    
                self.place_img(self.initial_x,self.initial_y)
                
                    
    
    def movement_collision_checking(self,dx,dy):
        canvas.update_idletasks()
        main_boundary=canvas.bbox(self.img_id)
        
        
        for i in image_class.lst:
            if(i!=self.img_id):
                boundary=canvas.bbox(i)
                #print(i,"yooo",boundary,main_boundary)
                if (dx > 0 and main_boundary[2] + dx >= boundary[0] and main_boundary[0] < boundary[2] and (main_boundary[3] in range(boundary[1]+1,boundary[3]-1) or main_boundary[1] in range(boundary[1]+1,boundary[3]-1) or (main_boundary[3]==boundary[3] and main_boundary[1]==boundary[1]))):
                    return 1
                if (dx < 0 and main_boundary[0] + dx <= boundary[2] and main_boundary[2] > boundary[0] and (main_boundary[3] in range(boundary[1]+1,boundary[3]-1) or main_boundary[1] in range(boundary[1]+1,boundary[3]-1) or (main_boundary[3]==boundary[3] and main_boundary[1]==boundary[1]))):
                    return 1
                if (dy > 0 and main_boundary[3] + dy >= boundary[1] and main_boundary[1] < boundary[3] and (main_boundary[0] in range(boundary[0]+1,boundary[2]-1) or main_boundary[2] in range(boundary[0]+1,boundary[2]-1) or (main_boundary[2]==boundary[2] and main_boundary[0]==boundary[0]))):
                    return 1
                if (dy < 0 and main_boundary[1] + dy <= boundary[3] and main_boundary[3] > boundary[1] and (main_boundary[0] in range(boundary[0]+1,boundary[2]-1) or main_boundary[2] in range(boundary[0]+1,boundary[2]-1) or (main_boundary[2]==boundary[2] and main_boundary[0]==boundary[0]))):
                    return 1

        return 0
    def collision_checking(self,dx,dy,imgID=0):
        canvas.update_idletasks()
        main_boundary=canvas.bbox(self.img_id)
        ##print(main_boundary)
        if(imgID==0):
            for i in image_class.lst:
                if(i!=self.img_id):
                    boundary=canvas.bbox(i)

                    
                    if(main_boundary[2]==boundary[0] and dx>0 and (main_boundary[3] in range(boundary[1]+1,boundary[3]-1) or main_boundary[1] in range(boundary[1]+1,boundary[3]-1) or boundary[3] in range(main_boundary[1]+1,main_boundary[3]-1) or boundary[1] in range(main_boundary[1]+1,main_boundary[3]-1) or (main_boundary[3]==boundary[3] and main_boundary[1]==boundary[1]))):
                        return 1
                    if(main_boundary[3]==boundary[1] and dy>0 and (main_boundary[0] in range(boundary[0]+1,boundary[2]-1) or main_boundary[2] in range(boundary[0]+1,boundary[2]-1) or boundary[0] in range(main_boundary[0]+1,main_boundary[2]-1) or boundary[2] in range(main_boundary[0]+1,main_boundary[2]-1) or (main_boundary[2]==boundary[2] and main_boundary[0]==boundary[0]))):
                        return 1
                    if(main_boundary[0]==boundary[2] and dx<0 and (main_boundary[3] in range(boundary[1]+1,boundary[3]-1) or main_boundary[1] in range(boundary[1]+1,boundary[3]-1) or boundary[3] in range(main_boundary[1]+1,main_boundary[3]-1) or boundary[1] in range(main_boundary[1]+1,main_boundary[3]-1) or (main_boundary[3]==boundary[3] and main_boundary[1]==boundary[1]))):
                        return 1
                    if(main_boundary[1]==boundary[3] and dy<0 and (main_boundary[0] in range(boundary[0]+1,boundary[2]-1) or main_boundary[2] in range(boundary[0]+1,boundary[2]-1) or boundary[0] in range(main_boundary[0]+1,main_boundary[2]-1) or boundary[2] in range(main_boundary[0]+1,main_boundary[2]-1) or (main_boundary[2]==boundary[2] and main_boundary[0]==boundary[0]))):
                        return 1
            
            return 0
        else:
            
            boundary=canvas.bbox(imgID)
            if(main_boundary[2]==boundary[0] and dx>0 and (main_boundary[3] in range(boundary[1]+1,boundary[3]-1) or main_boundary[1] in range(boundary[1]+1,boundary[3]-1) or boundary[3] in range(main_boundary[1]+1,main_boundary[3]-1) or boundary[1] in range(main_boundary[1]+1,main_boundary[3]-1) or (main_boundary[3]==boundary[3] and main_boundary[1]==boundary[1]))):
                return 1
            if(main_boundary[3]==boundary[1] and dy>0 and (main_boundary[0] in range(boundary[0]+1,boundary[2]-1) or main_boundary[2] in range(boundary[0]+1,boundary[2]-1) or boundary[0] in range(main_boundary[0]+1,main_boundary[2]-1) or boundary[2] in range(main_boundary[0]+1,main_boundary[2]-1) or (main_boundary[2]==boundary[2] and main_boundary[0]==boundary[0]))):
                return 1
            if(main_boundary[0]==boundary[2] and dx<0 and (main_boundary[3] in range(boundary[1]+1,boundary[3]-1) or main_boundary[1] in range(boundary[1]+1,boundary[3]-1) or boundary[3] in range(main_boundary[1]+1,main_boundary[3]-1) or boundary[1] in range(main_boundary[1]+1,main_boundary[3]-1) or (main_boundary[3]==boundary[3] and main_boundary[1]==boundary[1]))):
                return 1
            if(main_boundary[1]==boundary[3] and dy<0 and (main_boundary[0] in range(boundary[0]+1,boundary[2]-1) or main_boundary[2] in range(boundary[0]+1,boundary[2]-1) or boundary[0] in range(main_boundary[0]+1,main_boundary[2]-1) or boundary[2] in range(main_boundary[0]+1,main_boundary[2]-1) or (main_boundary[2]==boundary[2] and main_boundary[0]==boundary[0]))):
                return 1
    
            return 0
    @staticmethod
    def reset_everything():
        image_class.lst=[]
        image_class.removed_img_id=[]
        image_class.img_path=[]
        image_class.objects=[]
        image_class.should_destroy=[]
        image_class.movement_flag=0
    @staticmethod
    def delete_everything():
        for obj in image_class.objects:
            canvas.delete(obj.img_id)
        image_class.reset_everything()


    







def display_coding_buttons(tab,lst):
    for widget in tab.winfo_children():
        widget.pack_forget()
    for i in lst:
        i[0].pack(expand=True,anchor="w",pady=5,padx=300-i[1])
        
def check_ends(tempstk):
    global reducing_action_stack
    for i in tempstk:
        if isinstance(i,list):
            reducing_action_stack+=1
            check_ends(i)
        if (i=="end"):
            reducing_action_stack-=1
    return reducing_action_stack
def delete_coding_buttons(button,tab):
    global coding_buttons
    global to_do_list
    global action_stack
    global reducing_action_stack
    global action_button
    global action
    global button_size
    popup = CTk()
    popup.withdraw()  
    response = messagebox.askyesno("Confirmation", "Do you want to proceed?")
    if response:
        count=-1
        for i in coding_buttons:
            count+=1
            if (i[0]==button):
                start_index=count
                end_index=count
                end_index_for_to_do_list=count
                size=i[1]
                flag=0
                while(count+1<len(coding_buttons)):
                    count+=1
                    
                    if (coding_buttons[count][1]<size):
                        end_index=count
                        flag=1
                    else:
                        break
                start=coding_buttons[0:start_index]
                end=coding_buttons[end_index+1:]
                if (~flag):
                    end_index_for_to_do_list+=1
                reducing_action_stack=0
                def find_remain_part(tempstk,start,end):
                    count=0
                    while count<start:
                        for i in tempstk:
                            if isinstance(i,list):
                                tempstk=i
                            count+=1
                    if (len(tempstk)>2):
                        return tempstk[0:3]
                    return tempstk[0:2]
                def find_main_part(tempstk,remain):
                    stk=[]
                    for i in tempstk:
                        if (i==remain):
                            remain.pop(0)
                            pass
                        else:
                            stk.append(i)
                    return i
                remaining_part=find_remain_part(to_do_list,start_index*2,end_index_for_to_do_list*2+1)
                
                reducing_action_stack=check_ends(remaining_part)
                
                
                to_do_list=find_main_part(to_do_list,remaining_part)
                if (to_do_list==[]):
                    to_do_list.append(None)
                coding_buttons=start+end
                display_coding_buttons(tab,coding_buttons)
                for i in range(reducing_action_stack):
                    action_stack.pop()
                if (reducing_action_stack!=0):
                    action_button.destroy()
                action-=reducing_action_stack
                button_size+=action*15
                start_action(tab)
                break
    else:
        pass
                
                
def check_validity(index,text):
    if (index==1 or index==2 or index==3 or index==4 or index==6):
        if text.isdigit():
            return 1
        else:
            return 0
    else:
        return 1
    
def add_command(tempstk,ind,amt):
    if isinstance(tempstk,list):
        x=1
        x=add_command(tempstk[len(tempstk)-1],ind,amt)
        if x==None or x==1:
            if tempstk[len(tempstk)-1]=="end":
                return 1
            else:
                if (tempstk[0]==None):
                    tempstk.pop()
                    tempstk.extend([ind,amt])
                elif (tempstk[len(tempstk)-2]==5 or tempstk[len(tempstk)-2]==6 or tempstk[len(tempstk)-2]==7 or tempstk[len(tempstk)-2]==11):
                    tempstk.append([ind,amt])
                else:
                    tempstk.extend([ind,amt])
                return 0
        else:
            return 0
def mark_end(tempstk):
    global depth_count_in_list
    if isinstance(tempstk,list):
        x=1
        depth_count_in_list+=1
        x=mark_end(tempstk[len(tempstk)-1])
        if x==None or x==1:
            if tempstk[len(tempstk)-1]=="end":
                depth_count_in_list-=1
                return 1;
            else:
                tempstk.append("end")
                return 0;
        else:
            return 0;
    else:
        return 1;
def check_return(tempstk):
    if isinstance(tempstk,list):
        x=1
        x=check_return(tempstk[len(tempstk)-1])
        #print(x)
        if x==None or x==1:
            if tempstk[len(tempstk)-1]=="end":
                return 1;
            else:
                if (tempstk[len(tempstk)-2]!=5 and tempstk[len(tempstk)-2]!=6 and tempstk[len(tempstk)-2]!=7 and tempstk[len(tempstk)-2]!=11):
                    return 2;
                else:
                    return 0;
        elif x==2:
            return 2;
        else:
            return 0;
    else:
        return 1;
def mark_stop_end(tempstk):
    if isinstance(tempstk,list):
        x=1
        x=mark_stop_end(tempstk[len(tempstk)-1])
        if x==None or x==1 or x==2:
            if tempstk[len(tempstk)-1]=="end":
                return 1;
            else:
            
                ind=0
                for i in range(len(tempstk)):
                    ind=i
                    if isinstance(tempstk[i],list):
                        ind=tempstk[ind-2];
                        break
                if (ind==6 or ind==7):
                    if x==2:
                        return 0
                    tempstk.append("end")
                    return 0
                else:
                    tempstk.append("end")
                    return 2
                
        else:
            return 0;
def stop_action(tab):
    global action
    global button_width
    global to_do_list
    if (check_return(to_do_list[int(tabview.get().split()[1])-1])):
        mark_end(to_do_list[int(tabview.get().split()[1])-1])
        action_button.destroy()
        action_stack.pop()
        increase_button_size()
        start_action(tab)
    
def start_action(tab):
    global action_button
    if (len(action_stack)==0):
        return
    if (len(action_stack)>1):
        action_button.destroy()
    if action_stack[len(action_stack)-1]==5:
        string="Key pressed block"
    elif action_stack[len(action_stack)-1]==6:
        string="Repeat for block"
    elif action_stack[len(action_stack)-1]==8:
        string="Object touching wall block"
    elif action_stack[len(action_stack)-1]==7:
        string="Repeat forever block"
    elif action_stack[len(action_stack)-1]==11:
        string="When object touches other object block"
    action_button=CTkButton(main_window,text="Stop action "+string,command=lambda: stop_action(tab))
    action_button.place(x=50,y=650)
    
def increase_button_size():
    global button_size
    global action
    global no_of_dec_of_action_button
    button_size+=action[int(tabview.get().split()[1])-1]*15
    action[int(tabview.get().split()[1])-1]-=1
    no_of_dec_of_action_button-=1
   
def decrease_button_size():
    global button_size
    global no_of_dec_of_action_button
    button_size-=(action[int(tabview.get().split()[1])-1])*15
def open_popup(tab,button_text,index):
    global button_size
    global action
    global to_do_list
    popup = CTkToplevel(main_window)
    popup.title("Input Popup")
    popup.geometry("300x150")
    popup.lift()  
    popup.focus_force()
    CTkLabel(popup, text=ques_list[index]).pack(pady=5)
    popup.attributes('-topmost', True)
    entry = CTkEntry(popup)
    entry.pack(pady=5) 

    def submit():
        nonlocal button_text
        global action
        global to_do_list
        global coding_buttons
        global no_of_dec_of_action_button
        button_text=button_text.partition("__")
        text1=entry.get()
        if (check_validity(index,text1)):       #write this function
            if (index!=0 or index!=8):
                button_text=list(button_text)
                button_text[1]=str(text1)
            else:
                button_text=list(button_text)[0]
                button_text=button_text.partition("(")
                button_text=list(button_text)[1]
                button_text.append(text1)
            button=CTkButton(tab,text="".join(button_text),fg_color='blue',width=300)
            button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
            button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            coding_buttons.append([button,button_size])
            add_command(to_do_list[int(tabview.get().split()[1])-1],index,text1)
            if index==5 or index==6 or index==11:
                action[int(tabview.get().split()[1])-1]+=1
                
                decrease_button_size()
                action_stack.append(index)
                
                start_action(tab)
            popup.destroy()
            pass
        else:
            messagebox.showwarning("Warning", "Enter a correct value!")
            popup.destroy()
            open_popup(tab,"".join(list(button_text)),index)
            pass
    CTkButton(popup, text="Submit", command=submit).pack(pady=5)

def place_at_position_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"Place at (x,y)",0)
def move_step_right_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"Move __ steps right",1)
def move_step_left_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"Move __ steps left",2)
def move_step_up_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"Move __ steps up",4)
def move_step_down_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"Move __ steps down",3)
def key_pressed_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"When __ key is pressed",5)
def repeat_for_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"Repeat for __ times",6)
def repeat_forever_command():
    global action
    global to_do_list
    global coding_buttons
    tab=tabview.get()
    tab=(tab.split())[1]
    
    button=CTkButton(content_list[int(tab)-1],text="Repeat Forever",fg_color='blue',width=300)
    button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
    button.configure(command=lambda btn=button:delete_coding_buttons(btn,content_list[int(tab)-1]))
    action_stack.append(7)
    action[int(tabview.get().split()[1])-1]+=1
    coding_buttons.append([button,button_size])
    decrease_button_size()
    add_command(to_do_list[int(tab)-1],7,"")
    start_action(content_list[int(tab)-1])
def edge_replace_command():
    global to_do_list
    global action
    tab=tabview.get()
    tab=(tab.split())[1]
    
    add_command(to_do_list[int(tab)-1],8,"")
    button=CTkButton(content_list[int(tab)-1],text="If on edge Restart",fg_color='blue',width=300)
    button.pack(expand=True,anchor="w",pady=5,padx=action[int(tabview.get().split()[1])-1]*15)
def delete_me_command():
    global to_do_list
    global action
    tab=tabview.get()
    tab=(tab.split())[1]
    add_command(to_do_list[int(tab)-1],9,"")
    button=CTkButton(content_list[int(tab)-1],text="Delete me",fg_color='blue',width=300)
    button.pack(expand=True,anchor="w",pady=5,padx=action[int(tabview.get().split()[1])-1]*15)
def stop_command():
    global to_do_list
    global action
    global action_stack
    global action_button
    tab=tabview.get()
    tab=(tab.split())[1]
    add_command(to_do_list[int(tab)-1],10,"")
    button=CTkButton(content_list[int(tab)-1],text="Stop",fg_color='blue',width=300)
    button.pack(expand=True,anchor="w",pady=5,padx=action[int(tabview.get().split()[1])-1]*15)
    mark_stop_end(to_do_list[int(tab)-1])
    length=len(action_stack)
    for i in range(length-1,-1,-1):
        if (action_stack[i]!=6 and action_stack[i]!=7):
            action_stack.pop()
            action[int(tab)-1]-=1
            action_button.destroy()
            start_action(content_list[int(tab)-1])
        else:
            action[int(tab)-1]-=1
            action_stack.pop()
            action_button.destroy()
            start_action(content_list[int(tab)-1])
            break
def object_touch_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"When obj touches __",11)
def delete_object_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    tab=content_list[int(tab)-1]
    open_popup(tab,"Delete object __",12)
def object_touch_object_restart_command():
    tab=tabview.get()
    tab=(tab.split())[1]
    add_command(to_do_list[int(tab)-1],13,"")
    button=CTkButton(content_list[int(tab)-1],text="When obj touches others restart",fg_color='blue',width=300)
    button.pack(expand=True,anchor="w",pady=5,padx=action[int(tabview.get().split()[1])-1]*15)

def clear_tab():
    tab=content_list[int(tabview.get().split(" ")[1])-1]
    for widgets in tab.winfo_children():
        widgets.destroy()
    to_do_list[int(tabview.get().split(" ")[1])-1]=[None]
def addTab():
    # Add a tab to the Tabview
    
    global clear_tab_button
    global content_frame
    if (clear_tab_button==0):
        clear_tab_button=CTkButton(main_window,text="Clear current tab.",fg_color="blue",width=150,command=clear_tab)
        clear_tab_button.place(x=400,y=700)
    tabview.add("Tab "+str(len(tabs_list)+1))
    tab1 = tabview.tab("Tab "+str(len(tabs_list)+1))
    tabs_list.append(tab1)
    # Create a canvas directly inside the tab
    scroll_area_frame = CTkFrame(tab1, fg_color="transparent")
    scroll_area_frame.pack(fill="both", expand=True)
    scroll_area_frame_list.append(scroll_area_frame)
    canvas = CTkCanvas(scroll_area_frame,bg='black',width=350,height=600)
    v_scrollbar = CTkScrollbar(scroll_area_frame, orientation="vertical", command=canvas.yview)
    h_scrollbar = CTkScrollbar(scroll_area_frame, orientation="horizontal", command=canvas.xview)
    canvas.configure(yscrollcommand=v_scrollbar.set,xscrollcommand=h_scrollbar.set)

    # Create a frame to hold the content within the canvas
    content_frame = CTkFrame(canvas,width=350,height=600,fg_color='black',bg_color='black')
    content_list.append(content_frame)
    # Configure the canvas
    canvas.create_window((0, 0), window=content_frame, anchor="nw")
    content_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(
            scrollregion=canvas.bbox("all")
        )
    )

    # Pack the canvas and scrollbar
    canvas.grid(row=0, column=0, sticky="nsew")
    v_scrollbar.grid(row=0, column=1, sticky="ns")
    h_scrollbar.grid(row=1, column=0, sticky="ew")

    scroll_area_frame.rowconfigure(0, weight=1)
    scroll_area_frame.columnconfigure(0, weight=1)
    to_do_list.append([None])
    action.append(0)
def construct_buttons(tempstk,tab):
    global action
    for i in range(0,len(tempstk)):
        if isinstance(tempstk[i],int):
            if tempstk[i]==0:
                button=CTkButton(tab,text="Place at "+tempstk[i+1],fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==1:
                button=CTkButton(tab,text="Move "+tempstk[i+1]+" steps right",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==2:
                button=CTkButton(tab,text="Move "+tempstk[i+1]+" steps left",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==4:
                button=CTkButton(tab,text="Move "+tempstk[i+1]+" steps up",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==3:
                button=CTkButton(tab,text="Move "+tempstk[i+1]+" steps down",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==5:
                button=CTkButton(tab,text="When "+tempstk[i+1]+" key is pressed",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
                action[int(tabview.get().split()[1])-1]+=1
                construct_buttons(tempstk[i+2],tab)
            elif tempstk[i]==6:
                button=CTkButton(tab,text="repeat for "+tempstk[i+1]+" times",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
                action[int(tabview.get().split()[1])-1]+=1
                construct_buttons(tempstk[i+2],tab)
            elif tempstk[i]==7:
                button=CTkButton(tab,text="Repeat forever",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
                action[int(tabview.get().split()[1])-1]+=1
                construct_buttons(tempstk[i+2],tab)
            elif tempstk[i]==8:
                button=CTkButton(tab,text="If on edge Restart",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==9:
                button=CTkButton(tab,text="Delete me",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==10:
                button=CTkButton(tab,text="Stop",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==11:
                button=CTkButton(tab,text="When object touched "+tempstk[i+1],fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
                action[int(tabview.get().split()[1])-1]+=1
                construct_buttons(tempstk[i+2],tab)
            elif tempstk[i]==12:
                button=CTkButton(tab,text="Delete object "+tempstk[i+1],fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
            elif tempstk[i]==13:
                button=CTkButton(tab,text="When object touches others restart",fg_color='blue',width=300)
                button.configure(command=lambda btn=button:delete_coding_buttons(btn,tab))
                button.pack(expand=True,anchor="w",pady=5,padx=15*action[int(tabview.get().split()[1])-1])
        elif tempstk[i]=="end":
            #print(tempstk)
            action[int(tabview.get().split()[1])-1]-=1
            return
def dissect_list(tempstk):
    for i in range(len(tempstk)):
        addTab()
        construct_buttons(tempstk[i],content_list[i])
        if i==len(tempstk)-1:
            break
        
def save_to_file():
    popup = CTkToplevel(main_window)
    popup.title("Input Popup")
    popup.geometry("300x150")
    popup.lift()  # Bring to front
    popup.focus_force()
    CTkLabel(popup, text="Enter project name:").pack(pady=5)
    popup.attributes('-topmost', True)
    entry = CTkEntry(popup)
    entry.pack(pady=5)
    def submit():
        text=entry.get()
        with PROJECTS_FILE.open("a", encoding="utf-8") as fh:
            fh.write(text+"-"+str(to_do_list)+"-"+str(image_list)+'\n')
        popup.destroy()
    CTkButton(popup, text="Submit", command=submit).pack(pady=5)
def read_from_file():
    global to_do_list
    global image_list
    popup = CTkToplevel(main_window)
    popup.title("Input Popup")
    popup.geometry("300x150")
    popup.lift()  # Bring to front
    popup.focus_force()
    CTkLabel(popup, text="Choose project:").pack(pady=5)
    popup.attributes('-topmost', True)
    
    if not PROJECTS_FILE.exists():
        PROJECTS_FILE.touch()
    fh=PROJECTS_FILE.open("r", encoding="utf-8")
    lines=fh.readlines()
    print(lines)
    def on_select(choice):
        global image_list
        global to_do_list
        fh.close()
        popup.destroy()
        for i in range(len(lines)):
            if lines[i].split("-")[0]==choice:
                to_do_list=ast.literal_eval(lines[i].split("-")[1])
                image_list=ast.literal_eval(lines[i].split("-")[2])
                for i in image_list:
                    size=i[1]
                    sizelst=list(size)
                    sizelst.pop(0)
                    sizelst.pop(-1)
                    sizelst="".join(sizelst)
                    sizelst=sizelst.split(',')
                    
                    placement=i[2]
                    imglst=list(placement)
                    imglst.pop(0)
                    imglst.pop(-1)
                    imglst="".join(imglst)
                    
                    imglst=imglst.split(',')
                    image1=image_class(int(sizelst[0]),int(sizelst[1]),int(imglst[0]),int(imglst[1]),str(ASSETS_DIR / (i[0]+".png")),canvas)
    
                #read from image list also
        dissect_list(to_do_list)
    options=[]
    
    if (lines==[]):
        fh.close()
        messagebox.showwarning("Warning","Nothing is Stored")
        return
    for i in lines:
        options.append(i.split("-")[0])
    dropdown = CTkOptionMenu(master=popup, values=options, command=on_select)
    dropdown.pack(pady=5)
    dropdown.set("Projects")
def add_image():
    global image_list
    options=["red_ball","main_character"]
    popup = CTkToplevel(main_window)
    popup.title("Input Popup")
    popup.geometry("400x350")
    popup.lift()  # Bring to front
    popup.focus_force()
    CTkLabel(popup, text="Choose image:").pack(pady=5)
    popup.attributes('-topmost', True)
    img_to_add="a"
    def on_select(choice):
        img_to_add=choice
    def submit():
        #add to image list
        image_list.append([dropdown.get(),entry1.get(),entry2.get()])
        print(image_list)
        
        size=entry1.get()
        sizelst=list(size)
        sizelst.pop(0)
        sizelst.pop(-1)
        sizelst="".join(sizelst)
        sizelst=sizelst.split(',')
        
        placement=entry2.get()
        imglst=list(placement)
        imglst.pop(0)
        imglst.pop(-1)
        imglst="".join(imglst)
        
        imglst=imglst.split(',')
        image1=image_class(int(sizelst[0]),int(sizelst[1]),int(imglst[0]),int(imglst[1]),str(ASSETS_DIR / (dropdown.get()+".png")),canvas)
        popup.destroy()
        
        addTab()
        
    dropdown = CTkOptionMenu(master=popup, values=options, command=on_select)
    dropdown.pack(pady=5)
    dropdown.set(options[0])
    CTkLabel(popup, text="Enter size((x,y)):").pack(pady=5)
    popup.attributes('-topmost', True)
    entry1 = CTkEntry(popup)
    entry1.pack(pady=5)
    CTkLabel(popup, text="Enter position((x,y)):").pack(pady=5)
    popup.attributes('-topmost', True)
    entry2 = CTkEntry(popup)
    entry2.pack(pady=5)
    CTkButton(popup, text="Submit", command=submit).pack(pady=5)

def staggered_move_right(imgObj,steps):
    for i in range(steps):
        imgObj.movement(25,0)
        time.sleep(0.2)
def staggered_move_up(imgObj,steps):
    for i in range(steps):
        imgObj.movement(0,-25)
        time.sleep(0.2)
def staggered_move_down(imgObj,steps):
    for i in range(steps):
        imgObj.movement(0, 25)
        time.sleep(0.2)
def staggered_move_left(imgObj,steps):
    for i in range(steps):
        imgObj.movement(-25,0)
        time.sleep(0.2)

def when_condition(key,lst,imgObj):
    count=0
    for i in lst:
        if(i==1):
            imgObj.on_click(key,25*int(lst[count+1]))
        if(i==2):
            imgObj.on_click(key,-int(lst[count+1])*25)
        if(i==3):
            imgObj.on_click(key,int(lst[count+1])*25)
        if(i==4):
            imgObj.on_click(key,-int(lst[count+1])*25)
            
        if(i==10):
            return 1
    return 0




def forLoop(n,aclst,imgObj):
    flag=0
    lst =copy.deepcopy(aclst)
    for i in range(int(n)):
        count=0;
        for i in lst:
            if(i==0):
                imglst=list(lst[count+1])
                imglst.pop(0)
                imglst.pop(-1)
                imglst="".join(imglst)
                
                imglst=imglst.split(',')
                imgObj.place_img(int(imglst[0]),int(imglst[1]))
                lst.pop(count)
            if(i==1):
                threading.Thread(target=staggered_move_right,args=(imgObj,int(n))).start()
                lst.pop(count)
                lst.pop(count)
            if(i==2):
                threading.Thread(target=staggered_move_left,args=(imgObj,int(n))).start()
                lst.pop(count)
                lst.pop(count)
            if(i==3):
                threading.Thread(target=staggered_move_down,args=(imgObj,int(n))).start()
                lst.pop(count)
                lst.pop(count)
            if(i==4):
                threading.Thread(target=staggered_move_up,args=(imgObj,int(n))).start()
                lst.pop(count)
                lst.pop(count)
        

            if(i==5):
                a=when_condition(lst[count+1],lst[count+2],imgObj)
                if a==1:
                    flag=1
                    break
            if(i==6):
                forLoop(lst[count+1],lst[count+2],imgObj)
            if(i==7):
                foreverLoop(lst[count+1],lst[count+2],imgObj)
            if(i==8):
                imgObj.replace=1
                lst.pop(count)
            
            if(i==10):
                flag=1
                break
            if(i==11):
                objectTouchingObject(image_class.objects[int(lst[count+1])],lst[count+2],imgObj)
                lst.pop(count)
                lst.pop(count)
                lst.pop(count)
            if(i==13):
                imgObj.imageRestart=1
                lst.pop(count)
                lst.pop()
            count+=1
        if(flag==1):
            break



def foreverLoop(empty,aclst,imgObj):
    flag=0
    lst = copy.deepcopy(aclst)
    while 1:
        count=0;
        for i in lst:
            if(i==0):
                
                imglst=list(lst[count+1])
                imglst.pop(0)
                imglst.pop(-1)
                imglst="".join(imglst)
                
                imglst=imglst.split(',')
                imgObj.place_img(int(imglst[0]),int(imglst[1]))
                lst.pop(count)
            if(i==1):
                threading.Thread(target=staggered_move_right,args=(imgObj,500)).start()
                lst.pop(count)
                lst.pop(count)
            if(i==2):
                threading.Thread(target=staggered_move_left,args=(imgObj,500)).start()
                lst.pop(count)
                lst.pop(count)
            if(i==3):
                threading.Thread(target=staggered_move_down,args=(imgObj,500)).start()
                lst.pop(count)
                lst.pop(count)
            if(i==4):
                threading.Thread(target=staggered_move_up,args=(imgObj,500)).start()
                lst.pop(count)
                lst.pop(count)

            if(i==5):
                a=when_condition(int(lst[count+1]),lst[count+2],imgObj)
                if a==1:
                    flag=1
                    break
            if(i==6):
                forLoop(lst[count+1],lst[count+2],imgObj)
            if(i==7):
                foreverLoop(lst[count+1],lst[count+2],imgObj)
            if(i==8):
                imgObj.replace=1
                lst.pop(count)
            
            if(i==10):
                flag=1
                break
            if(i==11):
                objectTouchingObject(image_class.objects[int(lst[count+1])],lst[count+2],imgObj)
                lst.pop(count)
                lst.pop(count)
                lst.pop(count)
            if(i==13):
                imgObj.imageRestart=1
                lst.pop(count)
                lst.pop(count)
            if(i=='end'):
                lst.remove(i)
            
            count+=1
        if(len(lst)==0):
            break
        if(flag==1):
            break
        

def searching_the_list(aclst,imgObj):
    count=0;
    lst=copy.deepcopy(aclst)
    for i in lst:
        if(i==0):
            imglst=list(lst[count+1])
            imglst.pop(0)
            imglst.pop(-1)
            imglst="".join(imglst)
            
            imglst=imglst.split(',')
            imgObj.place_img(int(imglst[0]),int(imglst[1]))
        if(i==1):
            threading.Thread(target=staggered_move_right,args=(imgObj,int(lst[count+1]))).start()
        if(i==2):
            threading.Thread(target=staggered_move_left,args=(imgObj,int(lst[count+1]))).start()
        if(i==3):
            threading.Thread(target=staggered_move_down,args=(imgObj,int(lst[count+1]))).start()
        if(i==4):
            threading.Thread(target=staggered_move_up,args=(imgObj,int(lst[count+1]))).start()
        if(i==5):
            a=when_condition(lst[count+1],lst[count+2],imgObj)
            if a==1:
                break
        if(i==6):
            forLoop(lst[count+1],lst[count+2],imgObj)
        if(i==7):
            foreverLoop(lst[count+1],lst[count+2],imgObj)
        if(i==8):
            imgObj.replace=1
            
        
        if(i==10):
            break
        if(i==11):
            objectTouchingObject(image_class.objects[int(lst[count+1])],lst[count+2],imgObj)
            
            print(lst,count)
        if(i==13):
            imgObj.imageRestart=1
            
            ##print(lst)
        count+=1
def objectTouchingObject(imgObj2,lst,imgObj):
    for i in lst:
        if(i==12):
            imgObj.todestroy(imgObj2)
        if(i==9):
            imgObj.selfdelete(imgObj2)
        



def stop(lst):
    global image_list
    image_class.delete_everything()
    image_class.reset_everything()
    for i in image_list:
        size=i[1]
        sizelst=list(size)
        sizelst.pop(0)
        sizelst.pop(-1)
        sizelst="".join(sizelst)
        sizelst=sizelst.split(',')
        
        placement=i[2]
        imglst=list(placement)
        imglst.pop(0)
        imglst.pop(-1)
        imglst="".join(imglst)
        
        imglst=imglst.split(',')
        image1=image_class(int(sizelst[0]),int(sizelst[1]),int(imglst[0]),int(imglst[1]),str(ASSETS_DIR / (i[0]+".png")),canvas)
        
    

def start(lst,searching):
    global image_list
    image_class.delete_everything()
    image_class.reset_everything()
    
    
    lst=[]
    
    print(image_list)
    print(to_do_list)
    for i in image_list:
        size=i[1]
        sizelst=list(size)
        sizelst.pop(0)
        sizelst.pop(-1)
        sizelst="".join(sizelst)
        sizelst=sizelst.split(',')
        
        placement=i[2]
        imglst=list(placement)
        imglst.pop(0)
        imglst.pop(-1)
        imglst="".join(imglst)
        
        imglst=imglst.split(',')
        image1=image_class(int(sizelst[0]),int(sizelst[1]),int(imglst[0]),int(imglst[1]),str(ASSETS_DIR / (i[0]+".png")),canvas)
        lst.append(image1)
    
    for i in lst:
        i.stop=0
    for i in range(len(lst)):
        searching_the_list(searching[i],lst[i]);
    
    






global main_window
main_window=CTk()
main_window.geometry('1960x1100')
main_window.title('Main Page')
canvas = tk.Canvas(main_window, width=700, height=400, bg="white")
label=CTkLabel(main_window,text="Output Window",font = ('Helvetica',25,'bold'))
label.place(x=850,y=70)
label2=CTkLabel(main_window,text="Coding Window",font = ('Helvetica',25,'bold'))
label2.place(x=370,y=70)
label1=CTkLabel(main_window,text='SCRATCH',font = ('Helvetica',40,'bold'))
label1.place(x=550,y=10)
canvas.place(x = 1050, y = 180)
menu_frame = CTkScrollableFrame(main_window,fg_color = 'white' ,height = 630, width = 270, orientation="vertical")
menu_frame.pack(side = 'left', padx=10,pady=100,fill="y")
sizing_frame=CTkFrame(main_window,fg_color="grey",height=150,width=600)
sizing_frame.place(x=0,y=0)
add_tab_button = CTkButton(sizing_frame,text = "Add image", command = lambda:add_image())
add_tab_button.pack(padx=5,pady=5,side="left")
recieve_from_file_button = CTkButton(sizing_frame,text = "Take from file", command=read_from_file)
recieve_from_file_button.pack(padx=5,pady=5,side="left")
save_to_file_button=CTkButton(sizing_frame,text="Save to file", command=save_to_file)
save_to_file_button.pack(padx=5,pady=5,side="left")
global coding_frame
coding_frame = CTkFrame(main_window, fg_color ='grey',height = 580, width = 600)
coding_frame.place(x = 300, y = 100)
global tabview
tabview = CTkTabview(master=coding_frame,width=350,height=600)
tabview.pack(expand=True, fill="both")
global coding_tabs
menu_label = CTkLabel(menu_frame, text = "COMMANDS", fg_color = 'white', font = ('Helvetica',25,'bold')).pack(padx=55,pady=0)



place_at_position = CTkButton(menu_frame, text = "Place at (x,y)",command=place_at_position_command)
move_step_right = CTkButton(menu_frame, text = "Move __ steps right",command=move_step_right_command)
move_step_left = CTkButton(menu_frame, text = "Move __ steps left",command=move_step_left_command)
move_step_up = CTkButton(menu_frame, text = "Move __ steps up",command=move_step_up_command)
move_step_down = CTkButton(menu_frame, text = "Move __ steps down",command=move_step_down_command)
key_press = CTkButton(menu_frame, text = "When __ key is pressed",command=key_pressed_command)
repeat_for = CTkButton(menu_frame, text = "Repeat for __ times",command=repeat_for_command)
repeat_forever = CTkButton(menu_frame, text = "Repeat forever",command=repeat_forever_command)
if_edge_replace = CTkButton(menu_frame, text = "If on edge, restart",command=edge_replace_command)
delete_button = CTkButton(menu_frame, text = "Delete me",command=delete_me_command)
stop_button = CTkButton(menu_frame, text = "Stop",command=stop_command)
object_touch_object = CTkButton(menu_frame, text = "When object touches __",command=object_touch_command)
delete_object = CTkButton(menu_frame, text="Delete object __",command=delete_object_command)
object_touch_object_restart = CTkButton(menu_frame, text="When object touches others restart",command=object_touch_object_restart_command)
buttons_list.extend([place_at_position,move_step_right,move_step_left,move_step_up,move_step_down,key_press,repeat_for,
                     repeat_forever,if_edge_replace,delete_button,stop_button,object_touch_object,delete_object,object_touch_object_restart])
for i in buttons_list:
    i.pack(side = 'top',fill="y",pady=5)
    
lst=[]

btn1 = CTkButton(main_window, text="stop", command=lambda:stop(lst))
binding_list=[5,"w",[4,'1','end'],5,'d',[1,'1','end'],5,'a',[2,'1','end'],5,'s',[3,'1','end']]
btn = CTkButton(main_window, text="Start", command= lambda: (start(lst,to_do_list)))
btn1.place(x=800+50+100,y=400)

btnchecking=CTkButton(main_window,text="Insert image",command=lambda:image_class.image_choosing(["Sung Jin Woo","Asta","Gojo"]))

btn.place(x=650+50+100,y=400)

main_window.mainloop()
