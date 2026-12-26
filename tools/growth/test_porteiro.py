"""Testes do porteiro (25-12). Correr: python3 tools/growth/test_porteiro.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import porteiro as P
import score

# 1) pessoas, não palavras
assert score.people("Robin Williams was supposed to play it") == {'robin williams'}
assert score.people("Kevin Costner's trailer #clinteastwood") == {'kevin costner', 'clint eastwood'}
assert 'tommy cooper' not in score.people("Jilly Cooper was making pudding")
assert 'george michael' not in score.people("Michael Caine's first ever role")
# 2) lenda × lenda em hora de pico tem de ganhar a um anónimo fora de horas
a = P.avaliar("Jeff Daniels was driving Clint Eastwood when a truck came at them… #clinteastwood #jeffdaniels #fallon",
              "Can you tell me a story about Clint Eastwood? Clint Eastwood, yes.", duracao_s=59, hora_utc=19)
b = P.avaliar("A 95 year old man smelled his mother's perfume before he passed #dna #truestory",
              "So I remember when I was young", duracao_s=110, hora_utc=13)
assert a['p5'] > b['p5'] and a['p500'] < b['p500'], (a, b)
assert a['decisao'] in ('publicar', 'melhorar') and b['decisao'] in ('rejeitar', 'melhorar')
assert any('10 s' in r or 'setup' in r for r in b['razoes'])
assert 0 <= a['p5'] <= 1 and 0 <= a['p500'] <= 1
# 3) sem transcrição não inventa razões dos 10 s
c = P.avaliar("Bruce Springsteen jumped the wall at Graceland to meet Elvis #brucespringsteen #elvis", None, duracao_s=80, hora_utc=21)
assert not any('10 s' in r for r in c['razoes'])
# 4) a validação temporal corre e devolve base rates
v = P.validar(verbose=False)
assert v['n'] >= 30 and 0 < v['base_5k'] < 1
# 5) teto: índice entre 0 e 1 e marcas do molde >=50k
tt = P.teto("Russell Crowe turned down Lord of the Rings… it cost him $100 million #russellcrowe #howardstern", 74, 17)
assert 0 <= tt['indice_teto'] <= 1 and 'papel trocado/recusado' in tt['marcas_teto'] and 'custo concreto ($)' in tt['marcas_teto']
k = P.kpis('2026-12-24', verbose=False)
assert k['seguidores_semana'] == 1184 - 488 and k['clips_50k'] >= 3, k
print('OK — porteiro: pessoas, ordenação, razões e validação temporal')
