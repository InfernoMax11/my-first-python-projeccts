n = input("File type: ").lower()
if n.endswith(".jpg") or n.endswith(".jpeg"):
    print("image/jpeg")
elif n.endswith(".gif"):
    print("image/gif")
elif n.endswith(".png"):
    print("image/png")
elif n.endswith(".zip"):
    print("image/zip")
elif n.endswith(".txt"):
    print("image/txt")
else:
    print("application/octet-stream")