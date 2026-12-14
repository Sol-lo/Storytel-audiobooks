# Storytel-audiobooks
Exam project for hel-8048, looking at my audiobook listening statistics.  
I have collected my listening data from storytel (listening-history-2026-11-09.csv), and my ratings and TBR from my Fable account (star_ratings.csv). I will compare this data with wheather data, spesifically cloud coverage, to see if i read more when the weather is bad.  
Hypothesis:  
H1: Do I start or finish more books when it is overcast?  
    *see histogram.ipynb*  
H2: Do I like the books I read when it is overcast better?  
    *see heatmap.ipynb*  
H3: Is there a correlation between the speed at which I listen and how much I enjoyed the book?  
    *see scatterplot.ipynb*

## Anatomy of this repository
This repository has three main folders, as well as some less used files.  
The data folder contains csv's with my downloaded listeninghistory from my private Storytel and Fable accounts, as well as the latest updated cleaned files with paired weatherdata from Frost API.  
The figures folder contains saved versions of the figures I've made, as well as a drawing I made for this readme.  
The scripts folders contains all the scripts to make the figures, call the API and clean the datasets.

## Contributions
Contributions are always welcome, please feel free to fork with suggestions!

## Authorship and AI
All code is written by me (Solveig Løvseth). AI (copilot) has been used to troubleshoot, but not for generation of code or hypothesis with one exception, see below. Copilot has also been used for documentation, but all AI generated content has been read and approved by the author.  

Copilot has generated the code used to combine the two datasets in order to make the scatterplot. The code has then been modefied by me.

## Citation
If you want to cite this project, please use the citation (APA) below:  
Løvseth, S. (2026). Storytel-audiobooks. Academic source.

![Tegning av en rosa bokorm](figures/Bokorm.png)

## Practical
Exam submission on 14.12.26


