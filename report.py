def main():
    spacecraft = {"Name": "Voyager 1", "Distance": 163}
    spacecraft1 = {"Name": "James Webb telescope"}
    # .update is a pretty damn goood way to add things tto our dicts
    spacecraft1.update({"Distance": 0.01, "Orbit": "Sun"})
    print(createReport(spacecraft1))


def createReport(spacecraft):
    # .get is a method that allows us to get the certain value from the dict
    # and set the default value if theres no such value that were triyng to GET
    return f"""
    ========= REPORT =========

    Name: {spacecraft.get("Name", "Unknown")}
    Distance: {spacecraft.get("Distance", "Unknown")} AU
    Orbit: {spacecraft.get("Orbit","Unknown")}

    ==========================
    """
main()