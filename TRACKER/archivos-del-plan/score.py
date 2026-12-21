# criterios y pesos (suman 100)
W = {"margen":15,"velocidad":15,"inversion":10,"escala":10,"autosost":15,"afinidad":10,"demanda":10,"riesgo":10,"aprend":5}
# notas 1-5 (riesgo: 5 = menor riesgo); estimaciones de escritorio, a validar en Fase 0
D = {
1:("Consultoría / coaching",          "servicio",  dict(margen=5,velocidad=5,inversion=5,escala=2,autosost=1,afinidad=4,demanda=3,riesgo=3,aprend=3)),
2:("Automatización IA pymes (n8n)",  "servicio",  dict(margen=4,velocidad=5,inversion=5,escala=3,autosost=3,afinidad=5,demanda=4,riesgo=4,aprend=3)),
3:("Comunidad de pago (Skool)",      "audiencia", dict(margen=4,velocidad=2,inversion=4,escala=4,autosost=4,afinidad=5,demanda=3,riesgo=3,aprend=4)),
4:("Mini-apps educativas (producto)","digital",   dict(margen=4,velocidad=4,inversion=5,escala=4,autosost=4,afinidad=5,demanda=3,riesgo=4,aprend=4)),
5:("Curso de alto ticket",           "digital",   dict(margen=5,velocidad=2,inversion=4,escala=3,autosost=4,afinidad=3,demanda=3,riesgo=3,aprend=4)),
6:("Clipping y edición de videos",   "servicio",  dict(margen=3,velocidad=4,inversion=5,escala=2,autosost=1,afinidad=4,demanda=4,riesgo=3,aprend=3)),
7:("SaaS de nicho",                  "digital",   dict(margen=4,velocidad=1,inversion=2,escala=5,autosost=4,afinidad=4,demanda=2,riesgo=4,aprend=3)),
8:("Agencia marketing ecommerce",    "servicio",  dict(margen=4,velocidad=3,inversion=4,escala=3,autosost=2,afinidad=3,demanda=4,riesgo=4,aprend=3)),
9:("Gestión de redes locales",       "servicio",  dict(margen=3,velocidad=4,inversion=5,escala=2,autosost=1,afinidad=3,demanda=4,riesgo=4,aprend=2)),
10:("Marca propia importada",        "fisico",    dict(margen=4,velocidad=1,inversion=1,escala=4,autosost=3,afinidad=3,demanda=3,riesgo=2,aprend=5)),
11:("Venta ML/Amazon producto propio","fisico",   dict(margen=3,velocidad=2,inversion=2,escala=4,autosost=3,afinidad=3,demanda=3,riesgo=3,aprend=4)),
12:("Tienda Shopify de nicho",       "fisico",    dict(margen=3,velocidad=2,inversion=3,escala=4,autosost=3,afinidad=3,demanda=2,riesgo=4,aprend=3)),
13:("Dropshipping",                  "fisico",    dict(margen=2,velocidad=3,inversion=3,escala=3,autosost=3,afinidad=2,demanda=2,riesgo=2,aprend=3)),
14:("Print on demand",               "fisico",    dict(margen=2,velocidad=4,inversion=4,escala=3,autosost=4,afinidad=2,demanda=2,riesgo=4,aprend=2)),
15:("Sitio SEO con afiliados",       "audiencia", dict(margen=3,velocidad=1,inversion=4,escala=4,autosost=5,afinidad=3,demanda=3,riesgo=4,aprend=3)),
16:("Sitio de contenido con ads",    "audiencia", dict(margen=2,velocidad=1,inversion=4,escala=4,autosost=4,afinidad=2,demanda=2,riesgo=3,aprend=2)),
17:("Afiliación YouTube/TikTok",     "audiencia", dict(margen=3,velocidad=2,inversion=4,escala=3,autosost=2,afinidad=3,demanda=3,riesgo=4,aprend=3)),
18:("UGC / contenido para marcas",   "servicio",  dict(margen=3,velocidad=4,inversion=4,escala=3,autosost=2,afinidad=4,demanda=4,riesgo=4,aprend=3)),
19:("Freelance de sitios pymes",     "servicio",  dict(margen=3,velocidad=4,inversion=5,escala=2,autosost=1,afinidad=4,demanda=3,riesgo=4,aprend=2)),
20:("Plantillas Notion/Canva",       "digital",   dict(margen=2,velocidad=3,inversion=5,escala=3,autosost=4,afinidad=4,demanda=2,riesgo=4,aprend=2)),
21:("Bots de WhatsApp para comercios","servicio", dict(margen=4,velocidad=3,inversion=5,escala=3,autosost=4,afinidad=5,demanda=3,riesgo=3,aprend=3)),
22:("SEO local (Google Business)",   "servicio",  dict(margen=3,velocidad=3,inversion=5,escala=3,autosost=4,afinidad=3,demanda=3,riesgo=4,aprend=2)),
23:("Traducción / doblaje con IA",   "servicio",  dict(margen=3,velocidad=3,inversion=4,escala=3,autosost=3,afinidad=4,demanda=3,riesgo=3,aprend=3)),
24:("Tienda de nicho con marca",     "fisico",    dict(margen=3,velocidad=1,inversion=2,escala=4,autosost=3,afinidad=3,demanda=3,riesgo=3,aprend=4)),
25:("Curso de importación multipaís (método mixto)", "digital", dict(margen=4,velocidad=2,inversion=4,escala=5,autosost=4,afinidad=3,demanda=3,riesgo=2,aprend=4)),
}
rows=[]
for k,(name,grp,s) in D.items():
    total=sum(W[c]*s[c] for c in W)/5  # escala 0-100
    rows.append((round(total,1),k,name,grp,s))
rows.sort(reverse=True)
for r in rows:
    print(f"{r[1]:>2} {r[2]:<34} {r[3]:<10} {r[0]:>5}")
