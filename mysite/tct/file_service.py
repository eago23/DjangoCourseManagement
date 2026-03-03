from abc import ABC
import pandas as pd
from rest_framework.exceptions import ValidationError


class AbstractFileService(ABC):


   def create_course(self, params: dict):
       raise NotImplementedError


   def read_file(self, file):
       raise NotImplementedError


   def validate_columns(self, df):
       raise NotImplementedError


   def clean_dataframe(self, df):
       pass


class FileService(AbstractFileService):


    REQUIRED_COLUMNS = []



    def read_file(self, file):
        if file.name.endswith(".csv"):
            return pd.read_csv(file)

        if file.name.endswith(".xlsx"):
            return pd.read_excel(file)
        raise ValidationError("Only CSV or XLSX files are supported")

    def validate_columns(self, df):
        missing = set(self.REQUIRED_COLUMNS) - set(df.columns)
        if missing:
            raise ValidationError(
                f"Missing columns: {list(missing)}"
            )

    def clean_dataframe(self, df):
        df["starting_date"] = pd.to_datetime(df["starting_date"])
        df["ending_date"] = pd.to_datetime(df["ending_date"])

        df["teacher_id"] = df["teacher_id"].astype(int)

        df["students"] = df["students"].apply(
            lambda x: [int(i) for i in str(x).split("|") if i]
        )
        return df