from data_processing import VideoGameDataProcessor
from visualization import VideoGameVisualizer


def main():
    # Path to your dataset (keep same name as the original scripts)
    data_path = "Video_Games.xlsx"

    # 1) Load + quick EDA print
    processor = VideoGameDataProcessor(data_path).load().basic_eda_print()

    # 2) Get the dataframe
    df = processor.get_df()

    # 3) Run all plots
    viz = VideoGameVisualizer(df)
    viz.run_all()


if __name__ == "__main__":
    main()
