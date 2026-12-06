# -*- coding: utf-8 -*-
"""As integrações OPCIONAIS do Tandera (05/12/2026): os whisper-servers do ditado e da dublagem. Cada valor vem da variável de
ambiente com o mesmo nome; senão, do arquivo .env da pasta do Tandera (uma «CHAVE=valor» por linha; «#» comenta). Nenhum dos dois =
o padrão (vazio = a integração fica desligada). O .env é de cada máquina e não vai no pacote: o .env.exemplo lista as chaves, sem valor.
Módulo próprio, só biblioteca padrão: quem importa a peça «fala» lê daqui, sem depender da versão do base.py já carregada."""
import os

TANDERA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # a pasta do Tandera (onde mora o .env)
_CFG_LOCAL = None


def config_local(chave, padrao=""):
    global _CFG_LOCAL
    if os.environ.get(chave):
        return os.environ[chave]
    if _CFG_LOCAL is None:
        _CFG_LOCAL = {}
        try:
            with open(os.path.join(TANDERA, ".env"), encoding="utf-8-sig") as f:
                for linha in f:
                    linha = linha.strip()
                    if linha and not linha.startswith("#") and "=" in linha:
                        k, v = linha.split("=", 1)
                        _CFG_LOCAL[k.strip()] = v.strip().strip('"').strip("'")
        except OSError:
            pass
    return _CFG_LOCAL.get(chave) or padrao
