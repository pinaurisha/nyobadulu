from net_ops.checker import check_router_status, check_switch_status


def main():
    print("Nama: Shavina Naura Putri")
    print("NPM: 25782055")

    while True:
        print("\nMenu:")
        print("1. Cek Status Router")
        print("2. Cek Status Switch")
        print("3. Keluar")

        pilihan = input("Pilih: ")

        if pilihan == "1":
            print("Status Router:", check_router_status())

        elif pilihan == "2":
            print("Status Switch:", check_switch_status())

        elif pilihan == "3":
            break

        else:
            print("Pilihan salah")


if __name__ == "__main__":
    main()