import csv
import json
import sys


def main():
    try:
        if len(sys.argv) != 2:
            raise ValueError("Informe exatamente um caminho de CSV.")

        abertas = 0
        total = 0
        with open(sys.argv[1], encoding="utf-8-sig", newline="") as source:
            reader = csv.DictReader(source, strict=True)
            fields = reader.fieldnames or []
            if len(fields) != len(set(fields)):
                raise ValueError("Há colunas duplicadas.")
            if not {"id", "status"}.issubset(fields):
                raise ValueError("As colunas id e status são necessárias.")

            for row in reader:
                if None in row or any(value is None for value in row.values()):
                    raise ValueError("Há um registro com quantidade inválida de campos.")
                identifier = row["id"].strip()
                status = row["status"].strip().lower()
                if not identifier or status not in {"aberto", "fechado"}:
                    raise ValueError("Há um registro com id ou status inválido.")
                total += 1
                abertas += int(status == "aberto")

        print(json.dumps({"abertas": abertas, "total": total}, ensure_ascii=False))
        return 0
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(str(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
