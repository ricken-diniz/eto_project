import math


class Calculator():

    def __init__(self, z, ll, sigma=4.903*(10**-9), litoral=None, a=0.23, As=0.25, bs=0.5, cp=1.013*(10**-3), ep=0.622, lmb=2.45, g=0.082):
        self.z = z
        self.ll = ll
        self.a = a
        self.litoral = litoral
        self.As = As
        self.bs = bs
        self.sigma = sigma
        self.cp = cp
        self.ep = ep
        self.lmb = lmb
        self.g = g

        self.pressao_atmosferica_local()
        self.constante_psicometrica()
        print('\n')
        print('='*50)
        print('Constantes e variáveis fixas:')
        print(f'Altitude local (z): {self.z} m')
        print(f'Latitude local (ll): {self.ll} rad')
        print(f'Albedo (a): {self.a}')
        print(f'Coeficiente as (As): {self.As}')
        print(f'Coeficiente bs (bs): {self.bs}')
        print(f'Stefan-Boltzmann (sigma): {self.sigma}')
        print(f'Calor específico do ar (cp): {self.cp}')
        print(f'Razão entre o peso molecular do vapor de água pelo ar seco (ep): {self.ep}')
        print(f'Calor latente de vaporização da água (lmb): {self.lmb}')
        print(f'Constante solar (g): {self.g}')
        print(f'Pressão atmosférica local (P): {self.p} kPa')
        print(f'Constante psicométrica (gama): {self.gama} kPa °C-¹\n')

    def pressao_atmosferica_local(self):
        """
            z: Altitude local em metros
            P: Pressão atmosférica local em kPa
        """

        print('Calculando, com 1 casas de precisão, pressão atmosférica local pela fórmula: 101.3 * [(293 - 0.0065*z) / 293]^5.26')
        self.p = round(101.3 * (((293-0.0065*self.z)/293)**5.26), 1)
        return self.p


    def constante_psicometrica(self):
        """
            cp: Calor específico do ar seco a pressão constante, valor padrão igual a 1,013x10-³ MJ kg-¹ °C-¹
            ep: Razão entre o peso molecular do vapor de água pelo ar seco, valor padrão igual a 0,622
            lmb: calor latente de vaporização da água, valor padrão igual a 2,45MJ kg-¹
            P: Pressão atmosférica local
            gama: Constante psicométrica do ar, em kPa °C-¹
        """

        print('Calculando constante psicométrica pela fórmula com 3 casas de precisão: p * cp / (ep*lmb)')
        self.gama = round(self.p * (self.cp/(self.ep*self.lmb)), 3)
        return self.gama

    def temperatura_media_do_ar(self, tmax, tmin):
        """
            tmax: Temperatura máxima do ar no intervalo em C°
            tmin: Temperatura mínima do ar no intervalo em C°
            t: Temperatura média calculada em C°
        """

        t = (tmax + tmin)/2
        return t

    def pressao_saturacao_de_vapor_p_temperatura(self, t):
        """
            t: Temperatura do ar (mínima, máxima ou média) em C°
            eT: Pressão de saturação de vapor a dada temperatura em kPa
        """

        print('Fórmula: 0.6108 * exp[(17.27 * t) / (t + 237.3)]')
        expoente = (17.27 * t) / (t + 237.3)
        eT = round(0.6108 * math.exp(expoente), 5)
        print(f'Calculando, com 5 casas de precisão, eT -> 0.6108 * exp[(17.27 * {t}) / ({t} + 237.3)]: {eT}')
        return eT

    def declinacao_da_curva_de_pressao_de_saturacao(self, t):
        """
            t: Temperatura do ar média em C°
            eT: Pressão de saturação de vapor a dada temperatura média em kPa
            delta: Declinação da curva de pressão de saturação, em kPa °C-¹
        """

        eT = self.pressao_saturacao_de_vapor_p_temperatura(t)
        delta = round((4098 * eT)/(t + 237.3)**2, 4)
        return delta

    def pressao_saturacao_do_vapor(self, tmax, tmin):
        """
            eTmax: Pressão de saturação de vapor dada temperatura máxima, em kPa
            eTmin: Pressão de saturação de vapor dada temperatura mínima, em kPa
            es: Pressão de saturação do vapor, em kPa
        """
        print('(es)\n')
        print('Formula: es = (eTmax + eTmin) / 2')
        eTmax = self.pressao_saturacao_de_vapor_p_temperatura(tmax)
        print(f'Calculando pressão de saturação de vapor para temperatura máxima {tmax}: {eTmax}')
        eTmin = self.pressao_saturacao_de_vapor_p_temperatura(tmin)
        print(f'Calculando pressão de saturação de vapor para temperatura mínima {tmin}: {eTmin}')
        es = round((eTmax + eTmin) / 2, 5)
        print(f'Calculando pressão de saturação do vapor com 5 casas de precisão, ({eTmax} + {eTmin}) / 2: {es}')

        print('\n')
        return es

    def pressao_de_vapor_atual_do_ar(self, ur, t):
        """
            ur: Umidade relativa do ar em %
            eT: Pressão de saturação de vapor a dada temperatura média em kPa
            ea: Pressão de vapor atual do ar, em KPa
        """
        print('(ea)\n')
        print('Formula: ea = (ur/100) * eT')
        print(f'Calculando pressão de saturação de vapor para temperatura média {t}:')
        eT = self.pressao_saturacao_de_vapor_p_temperatura(t)

        ea = round((eT * ur / 100), 4)
        print(f'Calculando pressão de vapor atual do ar para umidade relativa {ur}% e pressão de saturação de vapor {eT} com 4 casas de precisão: {ea}')
        
        print('\n')
        return ea

    def dia_juliano(self, dia, mes, ano):
        """
            Dia, mes e ano relativos
            j: Dia em juliano
        """
        j = (275*mes/9 - 30 + dia)//1 - 2
        print('(j)\n')
        print('Calculando dia juliano pela fórmula (275*mes/9 - 30 + dia)//1 - 2:', j)
        
        print('Verificando se o ano é bissexto (divisível por 400 ou por 4 e não 100) para ajustar o dia juliano...')
        eh_bissexto = False
        if (ano % 100 != 0 and ano % 4 == 0) or ano % 400 == 0:
            eh_bissexto = True

        expression = 'não ' if eh_bissexto == False else ''
        print(f'O ano {ano} {expression}é bissexto.')

        if mes < 3:
            j = j + 2

        elif mes >= 3 and eh_bissexto:
            j = j + 1

        print('Ajustando o dia juliano')
        print('Se mes < 3, j = j + 2')
        print('Se mes >= 3 e ano bissexto, j = j + 1')
        print('Se nenhum dos casos, j permanece o mesmo')
        print('Resultado do dia juliano:', j)
        print('\n')

        return j

    def declinacao_do_sol(self, j):
        """
            j: Dia em juliano
            ds: Declinação do Sol, em rad
        """

        print('(ds)\n')
        print('Fórmula: 0.409 * sin(((2 * π * j) / 365) - 1.39)')
        sin = round(math.sin(((2 * math.pi * j) / 365) - 1.39), 4)
        print('Calculando, com 4 casas de precisão, seno de ((2 * π * j) / 365) - 1.39:', sin)
        ds = round(0.409 * sin, 4)
        print(f'Declinação do Sol em rad (4 casas de precisão), 0.409 * {sin}:', ds)
        print('\n')
        print('R: ',ds)
        print('\n')
        return ds

    def distancia_relativa_inversa_terra_sol(self, j):
        """
            j: Dia em juliano
            dr: Distância relativa inversa Terra Sol, em rad
        """

        print('(dr)\n')
        print('Fórmula: 1 + 0.033 * cos(2 * π * j / 365)')
        cos = round(math.cos(2 * math.pi * j / 365), 3)
        print('Calculando, com 3 casas de precisão, cosseno de (2 * π * j / 365):', cos)
        dr = round(1 + 0.033 * cos, 3)
        print('Distância relativa inversa Terra Sol em rad (3 casas de precisão), 1 + 0.033 * cosseno:', dr)
        print('\n')
        print('R: ',dr)
        print('\n')
        return dr

    def angulo_de_horario(self, ds):
        """
            ll: Latitude local em rad
            ds: Declinação do Sol, em rad
            ah: Ângulo de horário, em rad
        """

        print('(ah)\n')
        print('Fórmula: arccos(-tan(ll) * tan(ds))')
        ll_tan = round(math.tan(self.ll), 3)
        ds_tan = round(math.tan(ds), 3)
        print(f'Calculando, com 3 casas de precisão, tangente da latitude local ({self.ll}): {ll_tan}')
        print(f'Calculando, com 3 casas de precisão, tangente da declinação do sol ({ds}): {ds_tan}')
        ah = round(math.acos(-ll_tan * ds_tan), 3)
        print(f'Ângulo de horário em rad (3 casas de precisão), arccos(-{ll_tan} * {ds_tan}):', ah)
        print('\n')
        print('R: ',ah)
        print('\n')

        return ah

    def fotoperiodo(self, ah):
        """
            fotoperiodo: Fotoperíodo em horas
            ah: Ângulo de horário em rad
        """

        print('(ftp)\n')
        print('Fórmula: ah * 24/π')
        fotoperiodo = round(ah * 24/math.pi, 2)
        print(f'Fotoperíodo em horas (2 casas de precisão), {ah} * 24/π:', fotoperiodo)
        print('\n')
        print('R: ',fotoperiodo)
        print('\n')
        
        return fotoperiodo

    def radiacao_solar_extraterrestre(self, ds, dr, ah):
        """
            ll: Latitude local em rad
            ds: Declinação do Sol, em rad
            dr: Distância relativa inversa Terra Sol, em rad
            ah: Ângulo de horário, em rad
            g: Constante solar, em MJ * m-² * dia-¹
            ra: Radiação solar extraterrestre, em MJ * m-² * dia-¹
        """

        print('(ra)\n')
        print('Fórmula: (24 * 60 / π) * g * dr * [ah * sin(ll) * sin(ds) + cos(ll) * cos(ds) * sin(ah)]')
        sin = round(math.sin(self.ll) * math.sin(ds), 3)
        print(f'Seno de latitude local ({self.ll}) vezes o seno da declinação do sol ({ds}) (3 casas de precisão):', sin)
        cos = round(math.cos(self.ll) * math.cos(ds), 3)
        print(f'Cosseno de latitude local ({self.ll}) vezes o cosseno da declinação do sol ({ds}) (3 casas de precisão):', cos)
        
        equacao_p1 = round(ah * sin + cos * math.sin(ah), 3)
        print(f'Calculando, com 3 casas de precisão, a partir dos senos e cossenos calculados, ah * {sin} + {cos} * seno(ah):', equacao_p1)
        
        ra = round((24 * 60 / math.pi) * self.g * dr * equacao_p1, 2)
        print(f'Radiação solar extraterrestre com duas casas de precisão, (24 * 60 / π) * {self.g} * {dr} * {equacao_p1}:', ra)
        print('\n')
        print('R: ',ra)
        print('\n')


        return ra

    def radiacao_solar_global(self, ra, n = None, fotoperiodo = None, tmax = None, tmin = None, c = None):
        """
            ra: Radiação solar extraterrestre, em MJ * m-² * dia-¹
            as e bs: Coeficientes que expressão a fração de radiação que chega a superfície da Terra em dias nublados e sem nuvem, respectivamente.
            n: Insolação, em horas
            fotoperiodo: Fotoperíodo em horas 
            tmax: Temperatura máxima do ar no intervalo em C°
            tmin: Temperatura mínima do ar no intervalo em C°
            c: Nebulosidade, décimas de céu encoberto por nuvens (valor de 0 a 10)
            rs: Radiação solar global, em MJ * m-² * dia-¹
        """

        print('(rs)\n')
        if not self.litoral is None:

            if self.litoral:
                print('Local é litorâneo, então k = 0.192')
                k = 0.192
            else:
                print('Local não é litorâneo, então k = 0.162')
                k = 0.162

        if not (n == None or fotoperiodo == None):
            print('Calculando radiação solar global pela fórmula: (As + bs * n / fotoperiodo) * ra')
            rs = round((self.As + self.bs * n / fotoperiodo) * ra, 2)
            print(f'Radiação solar global, com 2 casas de precisão, ({self.As} + {self.bs} * {n} / {fotoperiodo}) * {ra}:', round(rs, 2))
        
        elif not (tmax == None or tmin == None or k == None):
            print('Calculando radiação solar global pela fórmula: k * (tmax - tmin)^0.5 * ra')
            square_temp = round((tmax - tmin)**0.5, 3)
            print(f'Calculando, com 3 casas de precisão, (tmax - tmin)^0.5 -> ({tmax} - {tmin})^0.5:', square_temp)
            rs = round(k * square_temp * ra, 2)
            print(f'Radiação solar global com 2 casas de precisão, k * {square_temp} * {ra}:', rs)

        else:
            print('Calculando radiação solar global pela fórmula: ra * (0.803 - 0.34*c - 0.458*c**2)')
            rs = ra * (0.803 - 0.34*c - 0.458*c**2)

        print('\n')
        print('R: ',rs)
        print('\n')
        return rs
        
    def saldo_de_radiacao_solar_de_ondas_curtas(self, rs):
        """
            rs: Radiação solar global, em MJ * m-² * dia-¹
            a: Albedo ou coeficiente de reflexão, adimensional
            rns: Saldo de radiação solar de ondas curtas, em MJ * m-² * dia-¹
        """

        print('(rns)\n')
        print('Fórmula: (1 - a) * rs')
        rns = round((1 - self.a) * rs, 2)
        print(f'Saldo de radiação solar de ondas curtas com 2 casas de precisão, (1 - {self.a}) * {rs}:', rns)
        print('\n')
        print('R: ',rns)
        print('\n')
        return rns

    def radiacao_solar_em_dias_sem_nuvens(self, ra):
        """
            ra: Radiação solar extraterrestre, em MJ * m-² * dia-¹
            z: Altitude local em metros
            as e bs: Coeficientes que expressão a fração de radiação que chega a superfície da Terra em dias nublados e sem nuvem, respectivamente.
            rso: Radiação solar em dias sem nuvens, em MJ * m-² * dia-¹
        """

        print('(rso)\n')
        if not self.z is None:
            print(f'Calculando radiação solar em dias sem nuvens pela fórmula (0.75 + (2 * 10**-5) * z) * ra: ')
            rso = round((0.75 + (2 * 10 ** -5) * self.z) * ra, 2)
            print(f'Radiação solar em dias sem nuvens com 2 casas de precisão, (0.75 + (2 * 10**-5) * {self.z}) * {ra}:', rso)

        else:
            print(f'Calculando radiação solar em dias sem nuvens pela fórmula (As + bs) * ra: ')
            rso = (self.As + self.bs) * ra
            print(f'Radiação solar em dias sem nuvens com 2 casas de precisão, ({self.As} + {self.bs}) * {ra}:', round(rso, 2))

        print('\n')
        print('R: ',rso)
        print('\n')
        return rso

    def saldo_de_radiacao_de_ondas_longas(self, tmax, tmin, ea, rs, rso):
        """
            tmax: Temperatura máxima do ar no intervalo em C°
            tmin: Temperatura mínima do ar no intervalo em C°
            ea: Pressão de vapor atual do ar, em KPa
            rs: Radiação solar global, em MJ * m-² * dia-¹
            rso: Radiação solar em dias sem nuvens, em MJ * m-² * dia-¹
            simga: Constante de Stefan-Boltzmann
            rnl: Saldo de radiação de ondas longas, em MJ * m-² * dia-¹
        """

        print('(rnl)\n')
        print('Fórmula: σ * [(tmax + 273.16)^4 + (tmin + 273.16)^4] / 2 * (0.34 - 0.14 * ea^0.5) * (1.35 * (rs / rso) - 0.35)')
        p1 = self.sigma * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2 
        print(f'Calculando  σ * [({tmax} + 273.16)^4 + ({tmin} + 273.16)^4] / 2:', p1)
        p2 = 0.34 - 0.14 * (ea ** 0.5)
        print(f'Calculando (0.34 - 0.14 * {ea}^0.5):', p2)
        p3 = 1.35 * (rs / rso) - 0.35
        print(f'Calculando (1.35 * ({rs} / {rso}) - 0.35):', p3)

        rnl = round(p1 * p2 * p3, 2)
        print(f'Saldo de radiação de ondas longas, com 2 casas de precisão: {p1} * {p2} * {p3}:', rnl)

        print('\n')
        print('R: ',rnl)
        print('\n')
        return rnl

    def saldo_de_radiacao_a_superficie(self, rns, rnl):
        """
            rns: Saldo de radiação solar de ondas curtas, em MJ * m-² * dia-¹
            rnl: Saldo de radiação solar de ondas longas, em MJ * m-² * dia-¹
            rn: Saldo de radiação a superfície, em MJ * m-² * dia-¹
        """

        print('(rn)\n')
        print('Fórmula: rns - rnl')
        rn = round(rns - rnl, 2)
        print(f'Saldo de radiação a superfície, com 2 casas de precisão: {rns} - {rnl}:', rn)

        print('\n')
        print('R: ',rn)
        print('\n')
        return rn

    def velocidade_do_vento(self, Vv, Zv):
        """
            Vv: Velocidade do vento, em metros por segundo
            Zv: Altura de mensuração da velocidade do vento, em metros
            u2: Velocidade do vento a 2,00 metros do solo, em metros por segundo
        """

        print('(u2)\n')
        print('Fórmula: Vv * 4.87 / ln(67.8 * Zv - 5.42)')
        u2 = round(Vv * 4.87 / math.log(67.8 * Zv - 5.42), 2)
        print(f'Velocidade do vento a 2 metros do solo, com 2 casas de precisão: {Vv} * 4.87 / ln(67.8 * {Zv} - 5.42):', u2)

        print('\n')
        print('R: ',u2)
        print('\n')
        return u2
    
    def eto_calculator(self, es, ea, rn, t, u2):
        delta = self.declinacao_da_curva_de_pressao_de_saturacao(t)

        p1 = 0.408 * delta * (rn - self.g)
        p2 = self.gama * 900 / (t + 273) * u2 * (es - ea)
        p3 = delta + self.gama * (1 + 0.34 * u2)

        eTo = (p1 + p2) / p3
        return eTo