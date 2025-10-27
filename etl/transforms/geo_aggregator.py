import pandas as pd
def aggregate_records(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby('day').agg(num_records=('id','count'), avg_sensor=('sensor_reading','mean')).reset_index()
