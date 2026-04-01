from netizen.ceker import check_router_status, check_switch_status
from tabulate import tabulate


def display_header():
    """Menampilkan header."""
    print("=" * 40)
    print("Nama  : Shavina Naura Putri")
    print("NPM   : 25782055")
    print("=" * 40)


def display_menu():
    """Menampilkan menu."""
    print("\nMenu:")
    print("1. Cek Status Router")
    print("2. Cek Status Switch")
    print("3. Keluar")


def main():
    """Program utama."""
    display_header()

    while True:
        display_menu()
        choice = input("Pilih menu (1-3): ")

        if choice == "1":
            status = check_router_status()
            table = [["Router", status]]
            print(
                tabulate(
                    table,
                    headers=["Perangkat", "Status"],
                    tablefmt="grid"
                    )
                )

        elif choice == "2":
            status = check_switch_status()
            table = [["Switch", status]]
            print(
                tabulate(
                    table,
                    headers=["Perangkat", "Status"],
                    tablefmt="grid"
                    )
                )

        elif choice == "3":
            print("Keluar dari program.")
            break

        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
