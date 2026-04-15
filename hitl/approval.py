def ask_approval(note):

    print("\nIMPORTANT NOTE:")
    print(note)

    decision = input(
        "Approve saving? (yes/no): "
    )

    return decision == "yes"