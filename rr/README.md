# Merged Games Dataset

This dataset is a comprehensive collection of Steam game information, pricing, and reviews data, merged from three original CSV files.

## Source Files
- `games_info.csv`: Contains game metadata including name, release date, developers, publishers, genres, and categories.
- `games_pricing.csv`: Contains pricing information including price, discount, and DLC count.
- `games_reviews.csv`: Contains review statistics including positive/negative reviews, scores, ownership estimates, and achievements.

## Merged Dataset
- **File**: `merged_games_dataset.csv`
- **Rows**: 126,337
- **Columns**: 18

## Columns Description
- `Game_Name`: The name of the game (string)
- `Release_Date`: Release date of the game (YYYY-MM-DD format, or NaN if unavailable)
- `Developers`: Game developers (string, comma-separated if multiple)
- `Publishers`: Game publishers (string, comma-separated if multiple)
- `Genres`: Game genres (string, comma-separated)
- `Categories`: Game categories/features (string, comma-separated)
- `Price`: Game price in USD (float, NaN if free or unavailable)
- `Discount`: Current discount percentage (integer, 0 if no discount)
- `DLC_Count`: Number of DLCs available (integer)
- `Positive`: Number of positive reviews (integer)
- `Negative`: Number of negative reviews (integer)
- `User score`: User score out of 100 (integer, or NaN)
- `Metacritic score`: Metacritic score (integer, or NaN)
- `Estimated owners`: Estimated number of owners (string range, e.g., "100000 - 200000")
- `Peak CCU`: Peak concurrent users (integer)
- `Reviews`: Review text excerpts (string, or NaN)
- `Recommendations`: Number of recommendations (integer)
- `Achievements`: Number of achievements (integer)

## Data Processing
- Merged on normalized game names (lowercased and stripped)
- Removed duplicates based on game name
- Parsed release dates to standard format
- Converted numeric columns to appropriate data types
- Handled missing values appropriately

## Usage
This dataset can be used for:
- Game market analysis
- Price vs. quality correlations
- Genre popularity studies
- Review sentiment analysis
- Developer/publisher insights

## Notes
- Some games may have missing information in certain columns
- Release dates are parsed where possible; invalid dates are set to NaN
- Pricing data reflects the state at the time of scraping
- Review data includes both positive and negative feedback metrics