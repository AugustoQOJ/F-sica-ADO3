import math

# p = m * v
# k = (1/2) * m * v^2
# j = m * (v2 - v1)
#
#delta(x) = x2 - x1
#
# delta(t) = tempo de contato
# Fmed = |j| / delta(t)
#
# Perfeitamente inelastica:
# v2 = ((Ma * V1a) + (Mb * V1b)) / (Ma + Mb)
# mu = (Ma * Mb) / (Ma + Mb)
# delta(k) = k2 - k1 = -(1/2) * mu * (v1 - v2)^2
#
# Elastica:
# va2 = (((Ma - Mb) * va1) + (2 * Mb * vb1)) / (Ma + Mb)
# vb2 - va2 = -(vb1 - va1)



class objetos:
    m = 0 # massa
    dir = 1

    registroV = [0, 0]
    v = 0 # velocidade

    registroP = [0, 0]
    p = 0

    registroK = [0, 0]
    k = 0

    j = 0 #impulso, mesma unidade de medida da energia (tambem a mesma unidade de medida do trabalho) I = F * delta(t)


    def __init__(self, velInicial, massa):
        self.m = massa
        
        if velInicial < 0:
            self.dir = -1

        self.v = abs(velInicial)
        self.registroV[1] = self.v

        #calculando valores individuais e salvando no registro de antes e depois
        self.p = self.m * self.v
        self.registroP[1] = self.p

        self.k = (1/2) * self.m * (self.v * self.v)
        self.registroK[1] = self.k

        self.j = self.m * (self.registroV[1] - self.registroV[0])

    #colisão não elastica perfeita
    def atualizar(self, velNova=None, mNova=None, reset=False):
        if reset:
            self.registroV = [0, 0]
            self.registroP = [0, 0]
            self.registroK = [0, 0]
            
            if velNova != None:
                self.dir = 1
                if velNova < 0:
                    self.dir = -1
                
                self.v = abs(velNova)
                self.registroV[1] = self.v
            if mNova != None:
                self.m = mNova

            #calculando valores individuais e salvando no registro de antes e depois
            self.p = self.m * self.v
            self.registroP[1] = self.p

            self.k = (1/2) * self.m * (self.v * self.v)
            self.registroK[1] = self.k

            self.j = self.m * (self.registroV[1] - self.registroV[0])

        else:
            if velNova != None:
                self.dir = 1
                if velNova < 0:
                    self.dir = -1
                
                self.v = abs(velNova)
                self.registroV[0] = self.v
            if mNova != None:
                self.m = mNova

            #calculando valores individuais e salvando no registro de antes e depois
            self.p = self.m * self.v
            self.registroP[0] = self.p

            self.k = (1/2) * self.m * (self.v * self.v)
            self.registroK[0] = self.k

            self.j = self.m * (self.registroV[1] - self.registroV[0])

       


    def inelast(self, tempoC, obj):
        if type(obj) != objetos:
            print("[erro, inelast]: Voce esta atribuindo obj ao tipo de objeto errado")
            return -1

        self.v = (self.p + obj.p) / (self.m + obj.m)
        self.registroV[0] = self.v
        
        #ira retornar v porque é bem mais facil e leve para o programa executar.
        self.atualizar()
        return self.v
    
    


