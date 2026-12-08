import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def cleaning_df(df):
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