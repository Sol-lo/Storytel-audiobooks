import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def cleaning_df(df):
    """Clean a Storytel listening-history DataFrame for analysis.

    Drop unused export columns, rename the retained fields, parse the start
    and stop timestamps, and calculate the elapsed time between them.

    Args:
        df: DataFrame containing columns from a Storytel listening-history
            export.

    Returns:
        A cleaned DataFrame with normalized column names, datetime start and
        stop values, an elapsed-time ``delta``, and ``delta_s`` in seconds.
    """
    return(df
           .drop(columns=[
               "Kunde-ID",
                "Antall tegn i boken",
                "Format"]
                 ) #choosing which columns to exclude
           .rename(columns = {"Boktittel" : "title",
                   "Bok-ISBN" : "isbn",
                   "Bokmerkeplassering" : "bookmark",
                   "Startdato" : "start",
                   "Siste bokmerke opprettet" : "stop"}
                   ) #renaming columns
           .assign(start = lambda x : pd.to_datetime(x.start), #lambda means were doing the same to every line in start
                   stop = lambda x : pd.to_datetime(x.stop),
                   delta = lambda x : x.stop - x.start, #how long have I spent reading the book
                   delta_s = lambda x : x.delta.dt.total_seconds() #readingtime (delta) converted to seconds
                   ) #rewriting start and stop columns to a better format and making new columns showing how loong it took to read the books   
    )

def cleaning_fable(df):
    """Clean a Fable book-export DataFrame for analysis.

    Drop unused export columns, rename the retained fields, parse ``date_read``
    as datetimes, and convert ``my_rating`` to integers.

    Args:
        df: DataFrame containing the columns from a Fable book export.

    Returns:
        A cleaned DataFrame with the selected columns and normalized types.
    """
    return(df
           .drop(columns=[
               "Average Rating", "Publisher", "Binding", "Year Published", "Date Added", "Bookshelves with positions", "Exclusive Shelf", "My Review", "Spoiler", "Private Notes", "Recommended For", "Recommended By", "Owned Copies", "Original Purchase Date", "Original Purchase Location", "Condition", "Condition Description", "BCID"]
                 ) #choosing which columns to exclude
            .rename(columns = {"Title" : "title",
                               "Author" : "author",
                               "ISBN" : "isbn",
                               "My Rating" : "my_rating",
                               "Original Publication Year" : "pub_year",
                               "Date Read" : "date_read",
                               "Bookshelves" : "bookshelves",
                               "Read Count" : "read_count"})
            .assign(date_read = lambda x : pd.to_datetime(x.date_read),
                    my_rating = lambda x : x.my_rating.astype(int)))