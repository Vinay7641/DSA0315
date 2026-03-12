dialog = "Can you help me?"

if dialog.endswith("?"):
    print("Dialog Act: Question")

elif dialog.endswith("!"):
    print("Dialog Act: Exclamation")

else:
    print("Dialog Act: Statement")