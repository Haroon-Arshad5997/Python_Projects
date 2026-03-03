items=[];a=[];b=[];c=[];d=[];e=[];f=[];g=[];h=[];i=[];j=[];k=[];l=[];m=[];n=[];o=[];p=[];q=[];r=[];s=[];t=[];u=[];v=[];w=[];x=[];y=[];z=[]
while True:
    cho=str(input("Enter item name OR Enter \'Exit\' to exit:"))
    if cho.lower() != 'exit':
        items.append(cho)
    else:
        break
    
for i1 in items:
    if i1.startswith(('a','A')):
        a.append(i1)
    elif i1.startswith(('b','B')):
          b.append(i1)
    elif i1.startswith(('c','C')):
          c.append(i1)
    elif i1.startswith(('d','D')):
          d.append(i1)
    elif i1.startswith(('e','E')):
          e.append(i1)
    elif i1.startswith(('f','F')):
          b.append(i1)
    elif i1.startswith(('g','G')):
          g.append(i1)
    elif i1.startswith(('h','H')):
          h.append(i1)
    elif i1.startswith(('i','I')):
          i.append(i1)
    elif i1.startswith(('j','J')):
          j.append(i1)
    elif i1.startswith(('k','K')):
          k.append(i1)
    elif i1.startswith(('l','L')):
          l.append(i1)
    elif i1.startswith(('m','M')):
          m.append(i1)
    elif i1.startswith(('n','N')):
          n.append(i1)
    elif i1.startswith(('o','O')):
          o.append(i1)
    elif i1.startswith(('p','P')):
          p.append(i1)
    elif i1.startswith(('q','Q')):
        q.append(i1)
    elif i1.startswith(('r','R')):
          r.append(i1)
    elif i1.startswith(('s','S')):
          s.append(i1)
    elif i1.startswith(('t','T')):
          t.append(i1)
    elif i1.startswith(('u','U')):
          u.append(i1)
    elif i1.startswith(('v','V')):
          v.append(i1)
    elif i1.startswith(('w','W')):
          w.append(i1)
    elif i1.startswith(('x','X')):
          x.append(i1)
    elif i1.startswith(('y','Y')):
          y.append(i1)
    elif i1.startswith(('z','Z')):
          z.append(i1)
print(f"A:{a}")
print(f"B:{b}")
print(f"C:{c}")
print(f"D:{d}")
print(f"E:{e}")
print(f"F:{f}")
print(f"G:{g}")
print(f"H:{h}")
print(f"I:{i}")
print(f"J:{j}")
print(f"K:{k}")
print(f"L:{l}")
print(f"M:{m}")
print(f"N:{n}")
print(f"O:{o}")
print(f"P:{p}")
print(f"Q:{q}")
print(f"R:{r}")
print(f"S:{s}")
print(f"T:{t}")
print(f"U:{u}")
print(f"V:{v}")
print(f"W:{w}")
print(f"X:{x}")
print(f"Y:{y}")
print(f"Z:{z}")
input()