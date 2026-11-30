# -*- coding: utf-8 -*-

import objts as fis

import matplotlib.pyplot as plt
import matplotlib.widgets as btns
import matplotlib.patches as patches
import matplotlib.animation as anim

plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial']

# -------------------------------------------------------------------------- Inicialização da GUI -------------------------------------------------------------------------- 
fig, tela = plt.subplots()
regiaoDeDesenho = 0.25
telaMem = None


# -------------------------------------------------------------------------- configuração dos sliders
maxX = 0.5
maxY = 0.45
centro = [(maxX/2),(maxY/2)]

margem = 0.02
alturas = 0.1
larguras = 0.05


c1 = [centro[0]-0.18, centro[1] + (maxY/3)]
c2 = [centro[0]-0.18, centro[1]]
c3 = [centro[0]-0.18, centro[1] - (maxY/3)]

origensX = [
    (c1[0] - (larguras/1.1)),
    (c1[0] + (larguras/1.1)),
    (c2[0]),
    (c3[0] - (larguras/1.1)),
    (c3[0] + (larguras/1.1))
]
origensY = [
    (c1[1] + (alturas/2) + margem),
    (c1[1] + (alturas/2) + margem),
    (c2[1] + margem),
    (c3[1] - (alturas/2) + margem),
    (c3[1] - (alturas/2) + margem)
]


# massa1 e massa2
eixoM1 = plt.axes([origensX[0], origensY[0], larguras, alturas])
eixoM2 = plt.axes([origensX[1], origensY[1], larguras, alturas])
M1 = btns.Slider(eixoM1, "m1 Kg", 0.01, 100.0, orientation="vertical")
M2 = btns.Slider(eixoM2, "m2 Kg", 0.01, 100.0, orientation="vertical")

# tempo de colisão
eixoT = plt.axes([origensX[2], origensY[2], larguras, alturas])
t = btns.Slider(eixoT, "t colisão ms", 0.01, 50.0, orientation="vertical") # para virar segundos * (10^(-3))

# Velocidade1 e Velocidade2
eixoV1 = plt.axes([origensX[3], origensY[3], larguras, alturas])
eixoV2 = plt.axes([origensX[4], origensY[4], larguras, alturas])
V1 = btns.Slider(eixoV1, "v1 m/s", 0.01, 50.0, orientation="vertical")
V2 = btns.Slider(eixoV2, "v2 m/s", 0.01, 50.0, orientation="vertical")

# Botões
eixoPausa = plt.axes([c2[0] + 0.25, c2[1] + (0.07 * 1), 0.13, 0.07])
eixoReset = plt.axes([c2[0] + 0.25, c2[1] - (0.07 * 1), 0.13, 0.07])

pausaAnim = False
btnPausa = btns.Button(eixoPausa, "Pausar", color="lightgreen", hovercolor="orange")
btnReset = btns.Button(eixoReset, "Reset", color="pink", hovercolor="red")

def pausaContinuar(dump): 
    global pausaAnim
    pausaAnim = not pausaAnim
    
    if pausaAnim:
        btnPausa.color = "yellow"
        btnPausa.label.set_text("Continuar")

    else:
        btnPausa.color = "lightgreen"
        btnPausa.label.set_text("Pausar")


btnPausa.on_clicked(pausaContinuar)


# -------------------------------------------------------------------------- Inicialização dos objetos físicos
obj1 = fis.objetos(V1.val, M1.val)
obj2 = fis.objetos((V2.val * -1), M2.val)


# -------------------------------------------------------------------------- configuração das saidas laterais (Velocidades e impulsos são escritos no bloco):
maxX = 0.5
minY = 0.6
centro = [(maxX/2), (0.985 - ((1.0-minY)/2))]

margem = 0.03
alturas = 0.04
larguras = 0.25

regiaoDeDesenho = larguras + 0.2 + 0.1


c1 = [(centro[0]-0.22), centro[1] + ((1.0-minY)/3)]
c2 = [(centro[0]-0.22), centro[1]]
c3 = [(centro[0]-0.22), centro[1] - ((1.0-minY)/3)]

origensX = [
    (c1[0]),
    (c1[0]),
    (c2[0]),
    (c2[0]),
    (c3[0])
]
origensY = [
    (c1[1] + alturas/1.6),
    (c1[1] - alturas/1.6),
    (c2[1] + alturas/1.6),
    (c2[1] - alturas/1.6),
    (c3[1] + alturas/2)
]
plt.subplots_adjust(left=regiaoDeDesenho)

# P_antes e P_atual
eixoP_antes = plt.axes([origensX[0], origensY[0], larguras+0.2, alturas])
eixoP_atual = plt.axes([origensX[1], origensY[1], larguras+0.2, alturas])
P_antes = btns.TextBox(eixoP_antes, '', initial=f"Momento linear anterior: NULL", textalignment="left")
P_atual = btns.TextBox(eixoP_atual, '', initial=f"Momento linear atual: {(obj1.registroP[1] + obj2.registroP[1]):.2f} N*s", textalignment="left")

# K_antes e K_depois
eixok_antes = plt.axes([origensX[2], origensY[2], larguras+0.2, alturas])
eixoK_atual = plt.axes([origensX[3], origensY[3], larguras+0.2, alturas])
K_antes = btns.TextBox(eixok_antes, '', initial=f"Energia cinética total anterior: NULL", textalignment="left")
K_atual = btns.TextBox(eixoK_atual, '', initial=f"Energia cinética total atual: {(obj1.registroK[1] + obj2.registroK[1]):.2f} J", textalignment="left")

# F_media
eixoFmedia = plt.axes([origensX[4], origensY[4], larguras, alturas])
FmediaTexto = btns.TextBox(eixoFmedia, '', initial=f"Força média: NULL", textalignment="left")



# -------------------------------------------------------------------------- Animação e config de tela:
limites = 1000

tela.set_xlim(0.0, limites)
tela.set_ylim(0.0, limites)

tamanhos = [obj1.m + 15, obj2.m + 15] # [corpo 1, corpo 2]

centroC1 = [
    tamanhos[0]/2,
    tamanhos[0]/2
]
centroC2 = [
    limites - (tamanhos[1]/2),
    tamanhos[1]/2
]

origemC1 = [
    centroC1[0] - (tamanhos[0]/2),
    centroC1[1] - (tamanhos[0]/2)
]
origemC2 = [
    centroC2[0] - (tamanhos[1]/2),
    centroC2[1] - (tamanhos[1]/2)
]

tJ1 = tela.text(centroC1[0], centroC1[1], f"J1: {obj1.j:.2f}", ha="center", va="center", fontsize=5, fontweight="bold") 
tJ2 = tela.text(centroC2[0], centroC2[1], f"J2: {obj2.j:.2f}", ha="center", va="center", fontsize=5, fontweight="bold") 

corpo1 = patches.Rectangle((origemC1[0], origemC1[1]), tamanhos[0], tamanhos[0], facecolor="r")
corpo2 = patches.Rectangle((origemC2[0], origemC2[1]), tamanhos[1], tamanhos[1], facecolor="g")


colidiu = False
def iniciar():
    tela.add_patch(corpo1)
    tela.add_patch(corpo2)
    return corpo1, corpo2, colidiu

# Funções de animação
def mover(f):
    global pausaAnim
    global estado
    global colidiu

    if pausaAnim:
        pass
    else:
        if (centroC1[0] + (tamanhos[0]/2)) >= (centroC2[0] - (tamanhos[1]/2)) and not colidiu: # Colisão
            colidiu = True
           
            vNova = obj1.inelast(t.val, obj2)
            obj2.atualizar(vNova)
            
            dif = (centroC1[0] + (tamanhos[0]/2)) - (centroC2[0] - (tamanhos[1]/2))
            centroC1[0] -= dif/2
            centroC2[0] += dif/2
            
            tJ1.set(x=centroC1[0]+(tamanhos[0]/2),y=centroC1[1])
            tJ2.set(x=centroC2[0],y=centroC2[1]+(tamanhos[0]/2))

            P_antes.set_val(f"Momento linear anterior: {(obj1.registroP[1] + obj2.registroP[1]):.2f} N*s")
            P_atual.set_val(f"Momento linear atual: {(obj1.registroP[0] + obj2.registroP[0]):.2f} N*s")

            K_antes.set_val(f"Energia cinética total anterior: {(obj1.registroK[1] + obj2.registroK[1]):.2f} J")
            K_atual.set_val(f"Energia cinética total atual: {(obj1.registroK[0] + obj2.registroK[0]):.2f} J")
            
            print(obj1.j + obj2.j)
            print(t.val * 0.0001)
            Fmed = abs(obj1.j + obj2.j) / (t.val * 0.0001)
            FmediaTexto.set_val(f"Força média: {Fmed:.2f} N")
        
        centroC1[0] += obj1.v * obj1.dir
        centroC2[0] += obj2.v * obj2.dir

        origemC1[0] = centroC1[0] - (tamanhos[0]/2) # Não precisa mover no y, pois é unidimensional.
        origemC2[0] = centroC2[0] - (tamanhos[1]/2)

        corpo1.set(x=origemC1[0], y=origemC1[1])
        tJ1.set(x=centroC1[0]+(tamanhos[0]/2),y=centroC1[1])

        corpo2.set(x=origemC2[0], y=origemC2[1])
        tJ2.set(x=centroC2[0],y=centroC2[1]+(tamanhos[0]/2))

    return corpo1, corpo2

def reset(dump):
    global telaMem
    global colidiu
    colidiu = False
    
    if telaMem != None:
        telaMem = None
    
    obj1.atualizar(V1.val, M1.val, True)
    obj2.atualizar(V2.val * -1, M2.val, True)

    tamanhos[0] = obj1.m + 15  # [corpo 1, corpo 2]
    tamanhos[1] = obj2.m + 15


    centroC1[0] = tamanhos[0]/2
    centroC1[1] = tamanhos[0]/2

    centroC2[0] = limites - (tamanhos[1]/2)
    centroC2[1] = tamanhos[1]/2


    origemC1[0] = centroC1[0] - (tamanhos[0]/2) # Não precisa mover no y, pois é unidimensional.
    origemC1[1] = centroC1[1] - (tamanhos[0]/2) 
    
    origemC2[0] = centroC2[0] - (tamanhos[1]/2)
    origemC2[1] = centroC2[1] - (tamanhos[1]/2)



    corpo1.set(x=origemC1[0], y=origemC1[1], width=tamanhos[0], height=tamanhos[0])
    tJ1.set(x=centroC1[0],y=centroC1[1], text=f"J1: {obj1.j:.2f}")
    
    corpo2.set(x=origemC2[0], y=origemC2[1], width=tamanhos[1], height=tamanhos[1])
    tJ2.set(x=centroC2[0],y=centroC2[1], text=f"J2: {obj2.j:.2f}")
    
    P_antes.set_val(f"Momento linear anterior: NULL")
    P_atual.set_val(f"Momento linear atual: {(obj1.registroP[1] + obj2.registroP[1]):.2f} N*s")

    K_antes.set_val(f"Energia cinética total anterior: NULL")
    K_atual.set_val(f"Energia cinética total atual: {(obj1.registroK[1] + obj2.registroK[1]):.2f} J")

    FmediaTexto.set_val(f"Força média: NULL")
    

    return corpo1, corpo2



btnReset.on_clicked(reset)
M1.on_changed(reset)
M2.on_changed(reset)
t.on_changed(reset)
V1.on_changed(reset)
V2.on_changed(reset)

telaMem = anim.FuncAnimation(fig, mover, init_func=iniciar)


#        v2Upd = obj1.inelast((t.val * (10^(-3))), obj2)
#        obj1.atualizar()
#        obj2.atualizar(v2Upd)
#        P_antes.set_val(f"Momento linear anterior: {(obj1.registroP[0] + obj2.registroP[0]):.2f} N*s")
#        P_atual.set_val(f"Momento linear atual: {(obj1.registroP[1] + obj2.registroP[1]):.2f} N*s")
#        K_antes.set_val(f"Energia cinética total anterior: {(obj1.registroK[0] + obj2.registroK[0]):.2f} J")
#        K_atual.set_val(f"Energia cinética total atual: {(obj1.registroK[1] + obj2.registroK[1]):.2f} J")

#        FmediaTexto.set_val(f"Força média: {(abs(obj1.j)/(t.val * (10^(-3)))):.2f} N")

plt.show()
