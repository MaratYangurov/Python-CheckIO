def clean_types(data):
    res_data = []
    for i in data:
        if not isinstance(i, str):
            res_data.append(i)
            continue

        try:
            res_data.append(int(i))
            continue
        except ValueError:
            pass
        try:
            res_data.append(float(i))
            continue
        except ValueError:
            pass

        if i == "True":
            res_data.append(True)
        elif i == "False":
            res_data.append(False)
        else:
            res_data.append(i)
    return res_data


result = clean_types(["42", "3.14", "True", "hello", "0", "-7", "False", "2.0"])
print(result) # [42, 3.14, True, "hello", 0, -7, False, 2.0]