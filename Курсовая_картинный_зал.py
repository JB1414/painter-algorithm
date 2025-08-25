import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle as PlotRectangle
import random

class Rectangle:
    def __init__(self, i, x1, y1, z1, x2, y2, z2):
        self.i = i
        self.x1 = x1
        self.y1 = y1
        self.z1 = z1
        self.x2 = x2
        self.y2 = y2
        self.z2 = z2

    def project(self):
        return self.x1, self.z1, self.x2, self.z2
    
class LinkedList:
    def __init__(self):
        self.head = None 

    def append(self, new_rect):
        
        new_node = Node1(new_rect)
 
        if self.head is None:
            self.head = new_node
            return 
   
        last = self.head
        while (last.next):
            last = last.next 
   
        last.next =  new_node  
        
        
    def add_to_covered_by(self, rect, stop_sign):
        
        present_rect = self.head
        for k in range(0, stop_sign):
            present_rect = present_rect.next
        present_rect.covered_by.append(rect)
        present_rect.count += 1
        
    def remove(self, key):
        temp = self.head 
        global a
        a = '!'
        if (temp is not None):
            if (temp.rect.i == key): 
                self.head = temp.next
                temp = None
                a = 'was in list'
                return
    
        while(temp is not None): 
            if temp.rect.i == key:
                a = 'was in list'
                break
            prev = temp 
            temp = temp.next 
   
        if(temp == None): 
            return
        
        prev.next = temp.next 
        temp = None
    def remove2(self, key):
        global a
        v = self.head
        
        for k in range(0, length):
            if v != None and v.count!=0:
               v.covered_by.remove(key)
               
               if a == 'was in list':
                   v.count -= 1
            
            v = v.next

def has_intersection(P, Q):
    if (P.x2 <= Q.x1 or P.x1 >= Q.x2 or P.z2 <= Q.z1 or P.z1 >= Q.z2):
        return False
    return True

def is_closer(P, Q):
    if P.x1 < Q.x1 and Q.x1 < P.x2:
        return P.y2 < Q.y1
    if Q.x1 < P.x1 and P.x1 < Q.x2:
        return P.y1 < Q.y2

class Node1:
    def __init__(self, rect):
        self.rect = rect
        self.next = None
        self.covered_by = LinkedList()
        self.count = 0
        
class Node2:
    def __init__(self, rect):
        self.rect = rect
        self.next = None



def build_graph(rectangles):
    n = len(rectangles)
    big_list = LinkedList()
    for i in range(n):
        big_list.append(rectangles[i])
        stop_sign = i
        for j in range(n):
            if i != j and has_intersection(rectangles[i], rectangles[j]) and is_closer(rectangles[j], rectangles[i]):
                big_list.add_to_covered_by(rectangles[j], stop_sign)

    return big_list

def topological_sort(graph):
    global length
    global stackk
    stackk = []
    vert = graph.head
    leng = length
    for g in range(0, leng):
        vert = graph.head
        for k in range(0, length):
                
            if vert!= None and vert.count == 0:
                stackk.append(vert.rect.i)
            if vert != None:
                vert = vert.next
        vert = graph.head
        for h in range(0, length):
            if vert!= None and vert.count == 0 and vert.rect.i in stackk:       
                graph.remove(vert.rect.i)
                length -= 1
                graph.remove2(vert.rect.i)
            if vert != None:
                vert = vert.next
                
    return stackk


def get_random_color():
    color = '#'
    color_values = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F']
    for _ in range(6):
        color += color_values[random.randrange(0, 16)]
    return color

def visualize(rectangles, sorted_rects):
    fig, ax = plt.subplots()

    max_x = 0
    max_y = 0

    for i in range(len(rectangles)):
        rect = rectangles[sorted_rects[i] - 1]
        x1, y1, x2, y2 = rect.project()
        if x2 > max_x:
            max_x = x2
        if y2 > max_y:
            max_y = y2
        color = get_random_color()
        ax.add_patch(PlotRectangle((x1, y1), x2 - x1, y2 - y1, color=color))


    plt.xlim(0, max_x + 3)
    plt.ylim(0, max_y + 3)
    plt.show()
    

stackk = []
rectangles = []
with open("input.txt", 'r') as file:
    for line in file:
        values = list(map(int, line.split()))
        i, x1, y1, z1, x2, y2, z2 = values
        rectangles.append(Rectangle(i, x1, y1, z1, x2, y2, z2))
        
length = len(rectangles)
graph = build_graph(rectangles)

a = '!'
sorted_rects = topological_sort(graph)
sorted_rects.reverse()
print(', '.join(map(str, sorted_rects)))
visualize(rectangles, sorted_rects)