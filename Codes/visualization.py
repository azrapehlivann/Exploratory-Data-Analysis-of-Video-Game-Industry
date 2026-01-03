# visualization.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


class VideoGameVisualizer:
    """
    Holds all visualizations in one place.
    IMPORTANT: Plot logic is preserved from the original separate scripts
    to keep the outputs consistent.
    """

    def __init__(self, df: pd.DataFrame):
        # Store the dataset used for all plots
        self.df = df

    def plot_genre_region_heatmap(self):
        """
        Original: azra
        Heatmap of preferred genres across regions.
        """
        # Set palette as in original script
        sns.set_palette("PuRd")

        # Crosstab: counts of Genre by Region
        pd_crosstab = pd.crosstab(self.df["Genre"], self.df["Region"])

        # Print table like original script
        print(pd_crosstab)

        # Title like original script
        plt.title("Preferred Genres Across Regions")

        # Heatmap
        sns.heatmap(pd_crosstab)

        # Show plot
        plt.show()

    def plot_multiplayer_vs_global_sales(self):
        """
        Original: azra2
        Bar chart showing effect of multiplayer mode on global sales.
        """
        # Set palette as in original script
        sns.set_palette("PuRd")

        # (Original script calculates this but doesn't use it; we keep it to match behavior)
        total_global_sales = self.df["Global_Sales"].sum()

        # catplot as in original script
        sns.catplot(data=self.df, kind="bar", x="Multiplayer_Mode", y="Global_Sales")

        # Labels and title (same text & padding)
        plt.xlabel("Multiplayer Mode")
        plt.ylabel("Global Sales (in Millions)")
        plt.title("Effects Of Multiplayer Mode On Global Sales", pad=-10)

        # Show plot
        plt.show()

    def plot_playtime_by_region_and_rating(self):
        """
        Original: ecril
        Bar chart of average playtime hours by Region and Rating.
        """
        # Set palette as in original script
        sns.set_palette("PuRd")

        # Group and compute average playtime
        playtime_by_region_rating = (
            self.df.groupby(["Region", "Rating"])["Playtime_Hours"].mean().reset_index()
        )

        # Figure size as original
        plt.figure(figsize=(12, 8))

        # Barplot: x=Rating, y=Playtime_Hours, hue=Region
        sns.barplot(
            x="Rating",
            y="Playtime_Hours",
            hue="Region",
            data=playtime_by_region_rating
        )

        # Titles/labels
        plt.title("Average Playtime Hours per Region and Rating")
        plt.xlabel("Rating")
        plt.ylabel("Average Playtime Hours")

        # Show plot
        plt.show()

    def plot_critic_user_sales_scatter(self):
        """
        Original: ecril2
        Scatterplot Critic_Score vs User_Score,
        bubble size + hue based on Global_Sales, plus diagonal dashed line.
        """
        # Set palette as in original script
        sns.set_palette("PuRd")

        # Figure size as original
        plt.figure(figsize=(12, 8))

        # Scatterplot with size/hue by Global_Sales
        sns.scatterplot(
            x="Critic_Score",
            y="User_Score",
            size="Global_Sales",
            sizes=(20, 200),
            hue="Global_Sales",
            data=self.df
        )

        # Titles/labels
        plt.title("Relationship Between Critic Score, User Score, and Global Sales")
        plt.xlabel("Critic Score")
        plt.ylabel("User Score")

        # Add the same black dashed diagonal line (min->max)
        plt.plot(
            [self.df["Critic_Score"].min(), self.df["Critic_Score"].max()],
            [self.df["User_Score"].min(), self.df["User_Score"].max()],
            color="black",
            linestyle="--",
            label="Diagonal Line"
        )

        # Legend and show
        plt.legend()
        plt.show()

    def plot_global_sales_violin_by_region(self):
        """
        Original: ilgin1
        Violin plot: distribution of Global_Sales by Region.
        """
        # Original script sets these (note: it overwrites palette to Reds)
        sns.set_palette("PuRd")
        sns.set(style="whitegrid", palette="Reds")

        # Violin plot
        sns.violinplot(x="Region", y="Global_Sales", data=self.df)

        # Titles/labels
        plt.title("Distribution of Global Sales Between Different Regions")
        plt.xlabel("Region")
        plt.ylabel("Global Sales")

        # Show
        plt.show()

    def plot_rating_sales_boxplots_per_region(self):
        """
        Original: ilgin2
        For each Region: create a separate boxplot (Rating vs Global_Sales).
        """
        # Same style settings as original script
        sns.set(style="whitegrid", palette="PuRd")

        # Unique regions
        regions = self.df["Region"].unique()

        # Loop regions and create one figure per region
        for region in regions:
            region_data = self.df[self.df["Region"] == region]

            # Create new figure (original uses plt.figure() without size)
            plt.figure()

            # Boxplot
            sns.boxplot(x="Rating", y="Global_Sales", data=region_data)

            # Titles/labels (same)
            plt.title(f"Box Plot for {region}")
            plt.xlabel("Rating")
            plt.ylabel("Global Sales")

        # Show all figures
        plt.show()

    def run_all(self):
        """Run all visuals in a consistent order (like a single integrated notebook/script)."""
        self.plot_genre_region_heatmap()
        self.plot_multiplayer_vs_global_sales()
        self.plot_playtime_by_region_and_rating()
        self.plot_critic_user_sales_scatter()
        self.plot_global_sales_violin_by_region()
        self.plot_rating_sales_boxplots_per_region()
