"""Gabarito do caminho padrão da D3 — o AMS com 60 casos e duas variantes.

Reproduz, sem rede, todos os números do gabarito:

    python ams_d3.py

1. lê os 60 casos rotulados (`casos-ams-60.csv`: os 30 da reserva da D2
   e os 30 da ampliação, C31 a C60 — ver FONTE-AMPLIACAO.md);
2. roda as duas variantes do agente, na ordem cronológica (o estado
   interno depende da ordem);
3. grava `acertos.csv` (o formato dos laboratórios 05 e 06) e
   `casos-linha-de-base.jsonl` (o artefato do Contrato de Saída da D3);
4. se o kit da disciplina (`comum/`, do pacote D3-05) estiver ao lado,
   imprime os intervalos, a comparação pareada e o tamanho de amostra.

A variante A é a linha de base da D2 (o `esqueleto.py` do D2-06, sem
alteração), copiada aqui para o script não depender do pacote da D2.
"""

from __future__ import annotations

import csv
import json
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
for _candidato in (AQUI / "comum", AQUI.parent / "comum",
                   AQUI.parent / "laboratorios" / "comum"):
    if _candidato.is_dir() and str(_candidato) not in sys.path:
        sys.path.insert(0, str(_candidato))

CASOS = AQUI / "casos-ams-60.csv"
SEMENTE = 20260901

# Limiares da linha de base da D2 (esqueleto.py do D2-06).
LIMITE_VIBRACAO = 7.0
LIMITE_TEMPERATURA = 78.0
FALHAS_PARA_INSPECAO = 2
JANELA_DIAS = 7
# Variante B: a faixa de atenção acima do limiar de vibração.
MARGEM_VIBRACAO = 0.5


class EstadoDaFrota:
    """Falhas observadas por família, dentro da janela (igual à D2)."""

    def __init__(self) -> None:
        self._falhas: list[tuple[str, date]] = []
        self._ultima: date | None = None

    def falhas_recentes(self, familia: str) -> int:
        if self._ultima is None:
            return 0
        limite = self._ultima.toordinal() - JANELA_DIAS
        return sum(1 for f, d in self._falhas
                   if f == familia and d.toordinal() >= limite)

    def registrar_desfecho(self, caso: dict) -> None:
        self._ultima = date.fromisoformat(caso["data"])
        if caso["falhou_depois"] == 1:
            self._falhas.append((caso["tipo_maquina"], self._ultima))


def variante_a(caso: dict, estado: EstadoDaFrota) -> str:
    """Linha de base da D2: limiar reativo, depois estado interno."""
    if caso["vibracao_mm_s"] > LIMITE_VIBRACAO or \
            caso["temperatura_c"] > LIMITE_TEMPERATURA:
        return "parar_para_manutencao"
    if estado.falhas_recentes(caso["tipo_maquina"]) >= FALHAS_PARA_INSPECAO:
        return "inspecionar_antes_de_operar"
    return "seguir_operando"


def variante_b(caso: dict, estado: EstadoDaFrota) -> str:
    """Faixa de atenção: vibração até 0,5 mm/s acima do limiar pede
    inspeção, não parada. Muda comportamento (a regra de decisão), não
    um parâmetro cosmético — é o que a AO1 exige de uma variante."""
    vib, temp = caso["vibracao_mm_s"], caso["temperatura_c"]
    if temp > LIMITE_TEMPERATURA or vib > LIMITE_VIBRACAO + MARGEM_VIBRACAO:
        return "parar_para_manutencao"
    if vib > LIMITE_VIBRACAO:
        return "inspecionar_antes_de_operar"
    if estado.falhas_recentes(caso["tipo_maquina"]) >= FALHAS_PARA_INSPECAO:
        return "inspecionar_antes_de_operar"
    return "seguir_operando"


def carregar() -> list[dict]:
    with CASOS.open(encoding="utf-8-sig", newline="") as arquivo:
        casos = list(csv.DictReader(arquivo))
    casos.sort(key=lambda c: c["data"])
    for c in casos:
        c["idade_meses"] = int(c["idade_meses"])
        for campo in ("temperatura_c", "vibracao_mm_s", "horas_desde_manutencao"):
            c[campo] = float(c[campo])
        c["falhou_depois"] = int(c["falhou_depois"])
    return casos


def rodar(casos: list[dict], variante) -> list[int]:
    estado, acertos = EstadoDaFrota(), []
    for c in casos:
        acertos.append(int(variante(c, estado) == c["acao_correta"]))
        estado.registrar_desfecho(c)
    return acertos


def main() -> None:
    casos = carregar()
    a, b = rodar(casos, variante_a), rodar(casos, variante_b)
    with (AQUI / "acertos.csv").open("w", newline="") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["linha_de_base", "faixa_de_atencao"])
        escritor.writerows(zip(a, b))
    with (AQUI / "casos-linha-de-base.jsonl").open("w", encoding="utf-8") as arquivo:
        for c in casos:
            entrada = {k: c[k] for k in ("data", "tipo_maquina", "idade_meses",
                                         "temperatura_c", "vibracao_mm_s",
                                         "horas_desde_manutencao")}
            arquivo.write(json.dumps({
                "id": c["id_caso"], "entrada": entrada,
                "rotulo": c["acao_correta"], "falhou_depois": c["falhou_depois"],
                "criterio_de_acerto": "decisão do agente igual ao rótulo",
            }, ensure_ascii=False) + "\n")
    print(f"{len(casos)} casos · A acerta {sum(a)} · B acerta {sum(b)}")
    print("gravados: acertos.csv, casos-linha-de-base.jsonl")

    try:
        from amostra import casos_para_diferenca, poder_para
        from comparar import comparar
        from reamostragem import intervalo
    except ImportError:
        print("\n(kit comum/ não encontrado ao lado: coloque a pasta comum/ do "
              "pacote D3-05 aqui para ver intervalos, teste e tamanho de amostra)")
        return

    for nome, vetor in (("A linha_de_base", a), ("B faixa_de_atencao", b)):
        ic = intervalo(vetor, semente=SEMENTE)
        print(f"{nome}: {sum(vetor)}/60 = {ic.estimativa:.4f} · "
              f"IC 95% [{ic.inferior:.4f}; {ic.superior:.4f}]")
    comp = comparar(a, b)
    dif = intervalo([y - x for x, y in zip(a, b)], semente=SEMENTE)
    print(comp.tabela.como_tabela())
    print(f"teste {comp.teste} · p = {comp.p_valor:.4f} · diferença "
          f"{100 * comp.diferenca:+.2f} pp · IC da diferença "
          f"[{100 * dif.inferior:+.2f}; {100 * dif.superior:+.2f}] pp")
    novos_a, novos_b = a[30:], b[30:]
    comp_novos = comparar(novos_a, novos_b)
    print(f"só C31–C60: A {sum(novos_a)}/30 · B {sum(novos_b)}/30 · "
          f"{comp_novos.teste} p = {comp_novos.p_valor:.4f}")
    taxa = sum(a) / len(a)
    for delta in (0.05, round(comp.diferenca, 4), 0.10):
        d = casos_para_diferenca(delta, taxa_base=taxa)
        print(f"tamanho de amostra para +{100 * delta:.2f} pp (base {taxa:.4f}): "
              f"{d.casos_pareados} pareados · {d.casos_independentes} independentes")
    print(f"poder com 60 pareados para +5 pp: "
          f"{poder_para(60, 0.05, taxa_base=taxa):.3f}")


if __name__ == "__main__":
    main()
