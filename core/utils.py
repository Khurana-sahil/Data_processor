import pandas as pd
from core.models import ProcessedData

def process_file(config):
    df = pd.read_csv(config["input_file"])

    for op in config.get("operations", []):
        if op["action"]=="filter":
            df=df[df[op["column"]]==op["value"]]
        elif op["action"]=="sort":
            df=df.sort_values(by=op["column"], ascending=op.get("ascending",True))
        elif op["action"]=="aggregate":
            df=df.groupby(op["group_by"])[op["agg_column"]].agg(op["agg_func"]).reset_index()

    output=config["output"]
    if output["type"]=="csv":
        path=f"media/{output['file_name']}"
        df.to_csv(path, index=False)
        return {"status":"success","output_file":path}

    if output["type"]=="database":
        for _, row in df.iterrows():
            ProcessedData.objects.create(data=row.to_dict())
        return {"status":"success","message":"Data stored in DB"}
