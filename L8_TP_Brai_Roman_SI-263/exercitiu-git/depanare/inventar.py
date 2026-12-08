import argparse
import json


def incarca(cale):
    with open(cale, encoding="utf-8") as fisier:
        tinte = json.load(fisier)
    return tinte


def port_numar(valoare):
    try:
        return int(valoare)
    except (TypeError, ValueError):
        return None


def inventariaza(tinte, prag):
    servicii = {}
    peste_prag = []
    for tinta in tinte:
        serviciu = tinta.get("serviciu", "necunoscut")
        port = port_numar(tinta["port"])
        if port is None:
            print(f"sar peste {tinta['ip']} : port invalid {tinta['port']}")
            continue
        servicii.setdefault(serviciu, []).append(port)
        if port > prag and tinta["ip"] not in peste_prag:
            peste_prag.append(tinta["ip"])
    return servicii, peste_prag


def salveaza_raport(cale, tinte, servicii, peste_prag, prag):
    raport = {
        "tinte_citite": len(tinte),
        "prag": prag,
        "servicii": servicii,
        "peste_prag": peste_prag,
    }
    with open(cale, "w", encoding="utf-8") as fisier:
        json.dump(raport, fisier, indent=2)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fisier")
    parser.add_argument("--prag", type=int, default=1024)
    argumente = parser.parse_args()

    tinte = incarca(argumente.fisier)
    print(f"Tinte citite: {len(tinte)}")
    servicii, peste_prag = inventariaza(tinte, argumente.prag)

    for serviciu, porturi in servicii.items():
        print(f"{serviciu}: {sorted(porturi)}")
    print(f"Peste {argumente.prag}: {peste_prag}")

    salveaza_raport(
        "raport_inventar.json",
        tinte,
        servicii,
        peste_prag,
        argumente.prag,
    )
    print("Raport salvat in raport_inventar.json")


if __name__ == "__main__":
    main()
