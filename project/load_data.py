def data_load(source: str):
    source = source.strip('\n').split('\n'); keys = source.pop(0).split(',')
    return [{k: s for k,s in zip(keys, string.split(','))} for string in source]
