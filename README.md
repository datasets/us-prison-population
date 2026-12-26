For half a century the United States held about 100,000 to 220,000 people in state and federal prisons. Then the number rose eightfold, from 196,000 in 1972 to a peak of 1.55 million in 2009. It fell to 1.17 million in 2021, then rose two years running to 1.21 million in 2023, 22% below that peak. This dataset gives the number of sentenced prisoners at the end of every year from 1925 to 2023, with the imprisonment rate per 100,000 residents where the Bureau of Justice Statistics (BJS) published it.

## What stands out

- **The rate was steady for 50 years.** From 1925 to 1972 it stayed between 79 and 137 prisoners per 100,000 residents.
- **It then more than quintupled**, to 506 per 100,000 in 2007 and 2008, the highest in the series.
- **The fall after 2009 was partial, and it stopped in 2021.** The count fell 14% in 2020 alone, as courts and admissions slowed in the pandemic. The rate reached a low of 350 per 100,000 in 2021 and was back up to 360 in 2023: below the peak, but about four times the level of the early 1970s.

## Data

- `data/prisoners.csv`: one row per year, 1925 to 2023 (1977 twice): the number of sentenced prisoners in state and federal prisons on 31 December, the imprisonment rate per 100,000 US residents, men and women separately to 1977, and the BJS report each figure comes from.

Who is counted changed over the years. To 1939 the count includes everyone sentenced to a state or federal prison or reformatory, misdemeanants as well as felons; from 1940 to 1970 it is adult felons; from 1971 it is prisoners sentenced to more than a year. To 1977 the count is of prisoners in each system's custody (its own facilities); from 1977 it is of prisoners under each system's jurisdiction, wherever they are held, which adds about 3%. 1977 is given both ways. Local jails are not included.

From 1978 each year takes the latest BJS report that covers it. The 1925-1977 figures come from the 1981 bulletin, which is the only source here with rates and a split by sex; the 1988 historical report revised five of its totals slightly (1950: 166,165; 1957: 195,256; 1968: 187,274; 1969: 197,136; 1970: 196,441). The 1978-81 rates are the bulletin's, worked out on counts within 0.2% of the later figures used here. The rate is blank for 1982 to 2002, which none of the source tables here cover. The 1925-81 figures were transcribed from the scanned BJS bulletin and checked: men and women add up to the total in every year but 1973, where the bulletin's own figures differ by 684, and the 1927 total, misprinted in the bulletin as 109,983, is corrected to 109,346 from the sum of its parts and the later BJS historical report.

## Source and licence

US Bureau of Justice Statistics, National Prisoner Statistics: [Prisoners 1925-81](https://bjs.ojp.gov/content/pub/pdf/p2581.pdf) (table 1, 1925-1981), checked against [Historical Statistics on Prisoners in State and Federal Institutions, Yearend 1925-86](https://bjs.ojp.gov/content/pub/pdf/hspsfiy25-86.pdf); Prisoners in 2012: Trends in Admissions and Releases (figure 1, 1978-2012); Prisoners in 2013 (table 5, rates 2003-2012); and [Prisoners in 2023: Statistical Tables](https://bjs.ojp.gov/library/publications/prisoners-2023-statistical-tables) (2013-2023). All source files are kept in `archive/`. A work of the US federal government, in the public domain in the US, and so is this package. Please credit the Bureau of Justice Statistics.

## Upkeep

Frozen snapshot, built on 19 December 2026. BJS publishes each year's Prisoners report about a year after the year ends; adding a year means saving its statistical tables in `archive/` and extending `scripts/build.py`, which rebuilds the file from the archived sources.
