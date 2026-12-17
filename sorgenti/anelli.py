from modello import *
target=out/'Sedi-stampabili'
target.mkdir(exist_ok=True)
def cylinder(r,z0,z1,x=0,y=0):
    return M.cylinder(z1-z0,r,r,80).translate((x,y,z0))
def plate(count):
    stop=(count-1)*10
    p=box((-stop-5,-22,0),(stop+5,22,4))+box((-stop-12,-15,0),(stop+12,15,4))
    for sign in (-1,1):
        for y in (-15,15): p+=cylinder(7,0,4,sign*(stop+5),y)
    for i in range(count):
        x=i*20-stop
        for sign in (-1,1):
            y=sign*10
            p+=cylinder(7.25,3,7.6,x,y)
            p-=cylinder(2,-1,9,x,y)
            p-=cylinder(.95,-1,9,x+4.6,y)
            p-=box((x,y-.95,6.65),(x+4.6,y+.95,9))
    return p
for num in (1,7):
    n='Piastra-14-sedi.stl' if num==7 else 'Provino-due-sedi.stl'
    piece=write(plate(num),target/n)
    assert piece.genus()==4*num
    assert len(piece.slice(5).to_polygons())==num*6
    assert len(split(read(target/n)))==1
    print('TEST',num*2,'sedi',num*2,'passaggi filo',piece.genus())
