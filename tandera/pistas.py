# -*- coding: utf-8 -*-
"""AS PISTAS do Tandera (B6, 02/11/2026): um motor só, e cada trabalho escolhe a PISTA = quais pistões (peças) ligam. Peça desligada não
carrega modelo nem placa (01/11: um motor só, que sabe quando desligar e ligar cada pistão; nunca dois motores).
Antes daqui eram dois programas: o Tandera (PC) e o motor do catálogo da Fly (fly-brutos-teste\\servidor_teste\\motor.py, entregue
em 02/11). O que aquele motor fazia de próprio na ANÁLISE virou a pista «bruto» (fotos inclusive); baixar do Drive, fila de máquinas
e subir mídia na ARDI eram do RunPod da Fly e não entram (o Flynder local roda no PC, com o material do próprio PC; 02/11).
As receitas do lote do RunPod (estudo\\reanalise-2026-11-01\\receitas.json) eram as pistas escritas fora do motor: agora moram aqui
(o receitas.json só diz que GRUPO do levantamento vai em que pista).

  tandera.cmd pistas                                  a lista
  tandera.cmd analisar <vídeo ou foto> --pista bruto  as peças da pista (+ as de que dependem; o guardado não roda)
  tandera.cmd fila <fila.json> | --pista X <arquivos/pastas>   vários, peça por peça (tandera\\fila.py)"""
import os

from .manifesto import PECAS, padrao

FOTOS = (".jpg", ".jpeg", ".png", ".heic", ".heif", ".webp")
VIDEOS = (".mp4", ".mov", ".m4v", ".mts", ".mxf", ".mkv", ".avi", ".webm")

PISTAS = {
    "bruto": dict(
        o_que="BRUTO de câmera/celular pro Flynder local (busca no material): o que o motor do catálogo fazia — fala no ms, rostos "
              "(quem + expressão), texto na tela, retrato da imagem e do som, Ovis (a fundação da busca), diário do Gemini e o índice "
              "da busca; cortes porque o bruto pode ter take emendado. Sem separação/batida/música (bruto não tem mixagem)",
        pecas=["preparo", "cortes", "fala", "rostos", "texto", "imagem", "som", "ovis", "diario", "busca"],
        fotos=["preparo", "rostos", "texto", "imagem", "diario", "busca"],
        nota="fala depende da separação no manifesto; no bruto a separação ENTREGUE é o próprio som (voz = resto = mix, custa 0), "
             "igual ao motor do catálogo, que transcrevia o som inteiro"),
    "editado": dict(
        o_que="vídeo EDITADO (Plexus, vlog, cliente, curso): tudo o que o PC roda por padrão, menos o olho (Gemma, ~metade do "
              "tempo de máquina: desde 01/11 o olho liga só em tutorial e Kakashi; o diário do Gemini já descreve o vídeo)",
        pecas=[p for p in padrao() if p != "olho"]),
    "editado-local": dict(
        o_que="vídeo editado de OUTRA pessoa, só pra estudar o padrão (01/12: vídeo de outra pessoa não gasta a cota diária do Gemini; "
              "o Gemma local substitui): o mesmo do «editado», mas NADA sai pra nuvem — sem o diário do Gemini (e sem a "
              "busca, que depende dele); o olho (Gemma local) descreve os shots no lugar",
        pecas=[p for p in padrao() if p not in ("diario", "busca", "camera")], profunda=["olho"]),
    "plexus-stems": dict(
        o_que="Plexus com os stems da mixagem (separação = os stems, custa 0); efeitos = qual arquivo da biblioteca tocou",
        pecas=["cortes", "fala", "separacao", "musica", "batida", "rotulos", "sinal", "efeitos", "ovis"], idioma="pt",
        stems={"voz": ["PLEXUS", "VOZES"], "musica": ["MUSICAS"], "efeitos": ["SFX", "DESIGNED"]}),
    "plexus": dict(
        o_que="Plexus sem stems (o separador faz voz/música/efeitos)",
        pecas=["cortes", "fala", "separacao", "musica", "batida", "rotulos", "sinal", "efeitos", "ovis"], idioma="pt"),
    "tutorial": dict(
        o_que="tutorial de som de outro criador (ex.: a aula de um curso de som): fala/texto/rótulos no vídeo inteiro, o pesado só nas janelas de exemplo",
        pecas=["fala", "texto", "rotulos"], profunda=["olho"], idioma="en", exemplos=True),
    "trailer": dict(
        o_que="trailer/vídeo de referência de som",
        pecas=["cortes", "fala", "separacao", "musica", "batida", "rotulos", "sinal", "efeitos", "ovis"], idioma="en"),
    "gameplay": dict(
        o_que="GAMEPLAY gravado (jogo + webcam + microfone) pra montagem automática (19/11: a análise direcionada pra montar gameplay, "
              "sem separar som, voz e efeito sonoro): fala no ms (as emendas do corte), cortes (troca de tela do jogo), texto na tela (menu, «você morreu», "
              "carregamento), Ovis (busca e movimento). As pausas pelo volume do microfone a skill de montagem mede (o «sinal» depende dos "
              "rótulos, que são da bateria som). Sem separação/música/batida/rótulos (o som próprio vale como separação, custa 0); o "
              "olho só na profunda (o mais caro)",
        pecas=["preparo", "cortes", "fala", "texto", "ovis"], profunda=["olho"], idioma="pt"),
    "kakashi": dict(
        o_que="sessão do Kakashi (tela + microfone + som do PC prontos): sem separação, cortes nem batida",
        pecas=["fala", "texto", "olho", "rotulos", "ovis"], profunda=["olho"], idioma="pt", video="tela.mp4", stems_kakashi={"voz": "fala.wav", "resto": "pc.wav"}),
}

# TRAVA DO OVIS (31/10 e 03/11: o Ovis, o modelo de embedding, é a FUNDAÇÃO; não pode faltar, nem no RunPod): toda pista que analisa
# vídeo liga o Ovis. O tutorial liga ele nas janelas de exemplo (janelas.PASSADA2), a decisão de 01/11 (o pesado só nos exemplos).
# AS BATERIAS (06/11: em vez da passagem completa em tudo, por bateria — o reconhecimento primeiro; a análise profunda, com os
# modelos que demoram mais, numa fase 2; o resto com calma, de madrugada). Cada peça do motor mora em UMA bateria:
#   reconhecimento = barata (~0,84 s de máquina por s de vídeo na 5070): roda em TUDO; é com ela que se escolhe o material
#   som            = a mixagem (separação/música/batida/rótulos/efeitos): só onde tem mixagem (editado, Plexus, trailer)
#   profunda       = cara (~8,8 s/s, 10×): movimento, câmera, boca, olho — só no material ESCOLHIDO pro vídeo (dias/takes)
# A pista diz o TIPO de vídeo; a bateria diz a FASE. Sem --bateria = a pista como sempre foi (o checklist mede isso).
BATERIAS = {
    "reconhecimento": ["preparo", "cortes", "fala", "entonacao", "texto", "rostos", "imagem", "som", "ovis", "sinal", "diario", "busca"],
    "som": ["separacao", "musica", "batida", "rotulos", "efeitos"],
    "profunda": ["corpo", "camera", "boca", "olho"],
}

# SÓ O RECONHECIMENTO POR PADRÃO (12/11, depois de ver a fila separando o áudio das aulas de um curso: separar áudio nesses casos é
# inútil e só lota o disco; separar a voz é raro, só na edição. Roda só o necessário, o reconhecimento; o mais profundo, só quando
# pedido). Sem --bateria (fila, checklist, analisar, RunPod) = só o reconhecimento;
# som (separação/música/batida/rótulos/efeitos) e profunda (movimento/câmera/boca/olho) só com --bateria som|profunda (ou --pecas) pedido
# de propósito. A separação que a fala/entonação/sinal pedem vira o PRÓPRIO som do vídeo (custa 0, como o bruto já fazia desde 06/11).
PADRAO = ["reconhecimento"]

for _n, _p in PISTAS.items():
    assert _p.get("exemplos") or "ovis" in (_p.get("pecas") or padrao()), f"pista {_n} sem o Ovis (a fundação da busca)"
_todas = [p for b in BATERIAS.values() for p in b]
assert len(_todas) == len(set(_todas)), "peça em duas baterias"
assert set(_todas) == {p for p, g in PECAS.items() if not g.get("ferramenta")},     f"peça sem bateria (ou bateria com peça que não existe): {set(_todas) ^ {p for p, g in PECAS.items() if not g.get('ferramenta')}}"
for _n, _p in PISTAS.items():
    for _x in (_p.get("pecas") or []) + (_p.get("fotos") or []):
        assert _x in PECAS and not PECAS[_x].get("ferramenta"), f"pista {_n}: peça {_x} não existe no manifesto"


def eh_foto(arq):
    return arq.lower().endswith(FOTOS)


def bateria_de(peca):
    return next(b for b, ps in BATERIAS.items() if peca in ps)


def pecas_da(pista, arquivo=None, baterias=None):
    """as peças que a pista liga pra este arquivo (foto liga só as de imagem), SÓ das baterias pedidas.
    baterias (06/11) = só as peças dessas baterias; «profunda» LIGA as peças caras (movimento, câmera, boca, olho) mesmo que a pista
    não as tenha por padrão — é a fase 2, só no material escolhido. Sem baterias = PADRAO (12/11: só o reconhecimento); «todas» = a
    pista inteira como era antes de 12/11 (só a pedido dele).
    Peça que depende de outra fora das baterias pedidas cai junto (ex.: o sinal lê os rótulos, que são da bateria som) — a separação não
    conta: sem a bateria som ela é o próprio som do vídeo (stems_da), custo 0."""
    if isinstance(baterias, str): baterias = [b.strip() for b in baterias.split(",") if b.strip()]
    if baterias == ["todas"]: return _pista_inteira(pista, arquivo)
    baterias = baterias or PADRAO
    for b in baterias:
        if b not in BATERIAS: raise SystemExit(f"bateria desconhecida: {b} (tem: {', '.join(BATERIAS)}, ou «todas»)")
    base_ = _pista_inteira(pista, arquivo)
    if "profunda" in baterias and not (arquivo and eh_foto(arquivo)):
        # a pista diz quais peças fundas fazem sentido nela (sessão do Kakashi = tela: só o olho); sem dizer = as quatro
        base_ = base_ + [p for p in PISTAS[pista].get("profunda", BATERIAS["profunda"]) if p not in base_]
    quer = {p for b in baterias for p in BATERIAS[b]}
    from .manifesto import ORDEM
    fica = [p for p in ORDEM if p in base_ and p in quer]
    pode = quer | set(BATERIAS["reconhecimento"])        # dependência do reconhecimento (preparo, cortes, fala) é barata: entra sempre
    mudou = True
    while mudou:
        mudou = False
        for p in list(fica):
            if any(d != "separacao" and d not in pode for d in PECAS[p]["depende"]):
                fica.remove(p); mudou = True
    return fica


def _pista_inteira(pista, arquivo=None):
    """todas as peças da pista (o que ela ligava antes de 12/11); None = as padrão do manifesto"""
    if pista not in PISTAS: raise SystemExit(f"pista desconhecida: {pista} (tem: {', '.join(PISTAS)})")
    P = PISTAS[pista]
    if arquivo and eh_foto(arquivo):
        if not P.get("fotos"): raise SystemExit(f"a pista {pista} não lê foto: {os.path.basename(arquivo)}")
        return list(P["fotos"])
    return list(P["pecas"]) if P.get("pecas") else padrao()


def stems_da(pista, arquivo, log=None, pecas=None):
    """stems que a pista entrega prontos pra este arquivo → (stems ou None, peças que caem). No bruto a separação é o PRÓPRIO som
    (voz = resto = o som do vídeo: custa 0; a fala transcreve o som inteiro, como no catálogo) — o mesmo jeito da 1ª passada das janelas
    (janelas.py): wav 48k tirado do vídeo, com a data do vídeo (cortar de novo dá a mesma assinatura). Vídeo que já tem separação de
    verdade fica com ela. Vídeo sem som: sem stems e sem as peças de som (fala, som).
    12/11 (separar áudio nesses casos é inútil; separar de verdade só quando for editar): em
    QUALQUER pista o próprio som vale como separação quando `pecas` (as que vão rodar) não pede a «separacao»; separação de verdade
    (BS-Roformer + BandIt) só quando ela vem pedida (--bateria som / --pecas separacao). pecas=None = o jeito antigo (só o bruto)."""
    if pista == "kakashi" and arquivo:
        # a sessão do Kakashi já vem separada: microfone (fala.wav) e som do PC (pc.wav) ao lado da tela.mp4
        d = os.path.dirname(os.path.abspath(arquivo)); st = PISTAS["kakashi"]["stems_kakashi"]
        achou = {k: os.path.join(d, v) for k, v in st.items() if os.path.exists(os.path.join(d, v))}
        return (achou, []) if "voz" in achou and "resto" in achou else (None, ["fala", "rotulos"])
    separar_de_verdade = pista != "bruto" and (pecas is None or "separacao" in pecas)
    if separar_de_verdade or not arquivo or eh_foto(arquivo): return None, []
    from . import base
    from .armazem import Analise
    video = os.path.abspath(arquivo)
    A = Analise(video)
    if A.tem("separacao") and not str(A.versao("separacao") or "").startswith("entregue-"): return None, []
    T = os.path.join(base.TANDERA, "trabalho", "som-proprio", os.path.basename(A.pasta)); os.makedirs(T, exist_ok=True)
    mix = os.path.join(T, "mix48k.wav")
    if not os.path.exists(mix):
        r = base.ffprobe(video, "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0")
        if not (r or "").strip():
            if log: log(f"{os.path.basename(video)}: sem trilha de som — fala e som ficam de fora")
            return None, ["fala", "som"]
        base.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-map", base.trilha_som(video) or "0:a:0", "-ac", "2", "-ar", "48000", "-c:a", "pcm_f32le",
                  "-bitexact", mix + ".tmp.wav"])
        mt = os.stat(video).st_mtime
        os.replace(mix + ".tmp.wav", mix); os.utime(mix, (mt, mt))
    return {"voz": mix, "resto": mix}, []
