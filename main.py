from solid_examples.dip import demo_dip
from solid_examples.isp import demo_isp
from solid_examples.lsp import demo_lsp
from solid_examples.ocp import demo_ocp
from solid_examples.srp import demo_srp


def main() -> None:
    print("=== SRP — единственная ответственность ===")
    demo_srp()
    print()

    print("=== OCP — открытость/закрытость ===")
    demo_ocp()
    print()

    print("=== LSP — подстановка Лисков ===")
    demo_lsp()
    print()

    print("=== ISP — разделение интерфейсов ===")
    demo_isp()
    print()

    print("=== DIP — инверсия зависимостей ===")
    demo_dip()


if __name__ == "__main__":
    main()
