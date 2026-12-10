import logging 

from de_learning.transform import transform_data
from de_learning.extract import extract_data
from de_learning.config import(
    COUNTRY_MAPPING_CODE,
    COUNTRY_MAPPING_NAME,
    INDICATOR_CODE,
    START_YEAR,
    END_YEAR,
    URL,
    PARAMS
)
from de_learning.storage import save_parquet
from de_learning.storage import load_parquet
from de_learning.storage import save_json


##Logging configuration
logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s",
                    filename="pipeline.log",
                    filemode="a"
                    )




def main():

    logging.info("Pipeline started.")
    logging.info("Starting Extract.")

    try:
        ## Extract
        all_records = extract_data(URL, PARAMS)
        logging.info(f"Extract completed. Records: {len(all_records)}")

        save_json(
            all_records,
            "data/raw/population_raw.json"
        )
        logging.info("Raw JSON file saved successfully.")
        
        logging.info("Starting Transform.")
        ## Transform
        final_df, rejected_records = transform_data(
            all_records,
            COUNTRY_MAPPING_CODE,
            COUNTRY_MAPPING_NAME,
            INDICATOR_CODE,
            START_YEAR,END_YEAR
        )

        logging.info(
            f"Transform completed. Valid records: {len(final_df)}, "
            f"Rejected records: {len(rejected_records)}"
        )

        # Storage
        save_parquet(
            final_df,
            "data/processed/population_data.parquet"
        )
        logging.info("Parquet file saved successfully.") 
        logging.info("Pipeline completed successfully.")

        # Output
        return final_df, rejected_records
    except:
        logging.exception("Pipeline failed.")
        raise



if __name__ == "__main__":
    final_df, rejected_records = main()

print(final_df.groupby("country_code").size())
print("Total records:", len(final_df))
print("Rejected records:", len(rejected_records))
