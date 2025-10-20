from calculator import Calculator
import math

def qdl():
    print('='*50)

if __name__ == '__main__':
    tmax = 32.7
    tmin = 23
    dia = 14
    mes = 10
    ano = 2007
    ll = -2.4
    litoral = False
    ur = 80.92
    Vv = 1.57
    Zv = 2
    z = 38
    g = 0.082
    a = 0.23
    As = 0.28
    bs = 0.498
    sigma = 4.903e-9
    print('Entradas:')
    print(f'Temperatura máxima (tmax): {tmax} °C')
    print(f'Temperatura mínima (tmin): {tmin} °C')
    print(f'Data: {dia}/{mes}/{ano}')
    print(f'Latitude local (ll): {ll}°')
    print(f'Litoral: {litoral}')
    print(f'Umidade relativa do ar (ur): {ur}%')
    print(f'Velocidade do vento (Vv): {Vv} m/s')
    print(f'Altura de mensuração da velocidade do vento (Zv): {Zv} m')
    print(f'Altitude local (z): {z} m')
    print(f'Constante solar (g): {g} MJ * m-² * dia-¹')
    print(f'Albedo ou coeficiente de reflexão (a): {a}')
    print(f'Coeficiente (As): {As}')
    print(f'Coeficiente (bs): {bs}')
    print(f'Stefan-Boltzmann (sigma): {sigma}')
    print('\n')
    qdl()
    print(f'Calculando latitude local: {ll} para rad, com 2 casas de precisão')
    ll = round(math.radians(ll), 2)
    print(f'Latitude local em rad: {ll}\n')
    qdl()
    calculator = Calculator(z, ll, litoral=litoral, g=g, a=a, As=As, bs=bs, sigma=sigma)
    t = calculator.temperatura_media_do_ar(tmax, tmin)
    qdl()
    print(f'Temperatura média do ar para {tmax} e {tmin} em °C: {t}\n')
    qdl()
    print(f'Dia juliano para {dia}/{mes}/{ano}: ')
    j = calculator.dia_juliano(dia, mes, ano)
    qdl()
    print(f'Calculando declinação do sol para dia juliano {j}: ')
    ds = calculator.declinacao_do_sol(j)
    qdl()
    print(f'Calculando distância relativa inversa terra-sol para dia juliano {j}: ')
    dr = calculator.distancia_relativa_inversa_terra_sol(j)
    qdl()
    print(f'Calculando ângulo de horário para latitude {ll} (em rad) e declinação do sol {ds}: ')
    ah = calculator.angulo_de_horario(ds)
    qdl()
    print(f'Calculando fotoperíodo para ângulo de horário {ah} (em rad): ')
    ftp = calculator.fotoperiodo(ah)
    qdl()
    print(f'Calculando pressão de vapor atual do ar para umidade relativa de {ur}% e temperatura média {t}: ')
    ea = calculator.pressao_de_vapor_atual_do_ar(ur, t)
    qdl()
    print(f'Calculando pressão de saturação do vapor para temperatura máxima {tmax} e mínima {tmin}: ')
    es = calculator.pressao_saturacao_do_vapor(tmax, tmin)
    qdl()
    print(f'Calculando radiação solar extraterrestre para declinação do sol {ds} (em rad), distância relativa inversa terra-sol {dr} e ângulo de horário {ah} (em rad): ')
    ra = calculator.radiacao_solar_extraterrestre(ds, dr, ah)
    qdl()
    print(f'Calculando radiação solar global para radiação solar extraterrestre {ra}, temperatura máxima {tmax} e mínima {tmin}: ')
    rs = calculator.radiacao_solar_global(ra=ra, tmax=tmax, tmin=tmin)
    qdl()
    print(f'Calculando radiação solar em dias sem nuvens para radiação solar extraterrestre {ra}: ')
    rso = calculator.radiacao_solar_em_dias_sem_nuvens(ra)
    qdl()
    print(f'Calculando saldo de radiação solar de ondas curtas para albedo {calculator.a} e radiação solar global {rs}: ')
    rns = calculator.saldo_de_radiacao_solar_de_ondas_curtas(rs)
    qdl()
    print(f'Saldo de radiação solar de ondas longas para temperatura máxima {tmax}, mínima {tmin}, pressão de vapor atual do ar {ea}, radiação solar global {rs} e radiação solar em dias sem nuvens {rso}: ')
    rnl = calculator.saldo_de_radiacao_de_ondas_longas(tmax, tmin, ea, rs, rso)
    qdl()
    print(f'Calculando saldo de radiação à superfície para saldo de radiação solar de ondas curtas {rns} e saldo de radiação de ondas longas {rnl}: ')
    rn = calculator.saldo_de_radiacao_a_superficie(rns, rnl)
    qdl()
    print(f'Calculando velocidade do vento para 2 metros de altura, a partir da velocidade média {Vv} capturada a {Zv} metros: ')
    u2 = calculator.velocidade_do_vento(Vv, Zv)
    qdl()

    print(f'Declinação do sol em graus:', math.degrees(ds))
    print('Declinação da curva de pressão de saturação (delta):',calculator.declinacao_da_curva_de_pressao_de_saturacao(t))
    print('Diferença de pressão de saturação (es - ea):', round(es-ea, 4))
    print('Radiação solar global (Rs):', rs)
    print('Saldo de radiação à superfície (Rn):', rn)
    print('Constante psicométrica (gama):', calculator.constante_psicometrica())
    print('Velocidade do vento a 2 metros (u2):', u2)
    print('Evapotranspiração de referência (ETo):', calculator.eto_calculator(es, ea, rn, t, u2))