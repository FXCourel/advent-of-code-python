def convert_str_array_to_int(data, base=10):
    for i in range(len(data)):
        if type(data[i]) is list:
            convert_str_array_to_int(data[i], base)
        else:
            try:
                data[i] = int(data[i], base=base)
            except:
                pass

def convert_str_dic_to_int(data: dict, base=10):
    for k in data.keys():
        if type(data[k]) is dict:
            convert_str_dic_to_int(data[k], base)
        if type(data[k]) is list:
            convert_str_array_to_int(data[k], base)
        else:
            try:
                data[k] = int(data[k], base=base)
            except:
                pass

def clean_str_array(data: str, char_to_remove=''):
    indexes_to_remove = []
    for i in range(len(data)):
        if type(data[i]) is list:
            clean_str_array(data[i], char_to_remove)
        else:
            if data[i] == char_to_remove:
                indexes_to_remove.append(i)
    for i in reversed(indexes_to_remove):
        del data[i]