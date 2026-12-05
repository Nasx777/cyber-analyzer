
"""
Menu principal do Cyber Analyzer.
"""


def show_menu() -> None:
    """Exibe as opções disponíveis."""

    print("\n" + "=" * 50)
    print("              CYBER ANALYZER")
    print("       PERSONAL CYBERSECURITY TOOLKIT")
    print("=" * 50)

    print("\n[1] Password Security")
    print("[2] Hash & File Integrity")
    print("[3] Log Analyzer")
    print("[4] Network Analyzer")
    print("[5] IP & Subnet Analyzer")

    print("\n[0] Sair")
    print("=" * 50)


def run_menu() -> None:
    """Controla a navegação do menu principal."""

    while True:
        show_menu()

        choice = input("\nEscolha um módulo: ").strip()

        if choice == "0":
            print("\nEncerrando o Cyber Analyzer...")
            break

        elif choice == "1":
            print("\nPassword Security ainda está em desenvolvimento.")

        elif choice == "2":
            print("\nHash & File Integrity ainda está em desenvolvimento.")

        elif choice == "3":
            print("\nLog Analyzer ainda está em desenvolvimento.")

        elif choice == "4":
            print("\nNetwork Analyzer ainda está em desenvolvimento.")

        elif choice == "5":
            print("\nIP & Subnet Analyzer ainda está em desenvolvimento.")

        else:
            print("\nOpção inválida. Tente novamente.")

