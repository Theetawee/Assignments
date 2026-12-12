cups_sold = 200  # global variable


def update_sales():
    # Variable shadowing: this local cups_sold has the same name as the
    # global one, so inside this function Python uses the local value (250)
    # and the global value (200) is hidden unless we ask for it directly.
    cups_sold = 250
    print("Local cups_sold:", cups_sold)
    print("Global cups_sold:", globals()["cups_sold"])


update_sales()
print("Outside the function:", cups_sold)
