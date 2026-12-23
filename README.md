Brazil's farms used about 755,000 tonnes of pesticide in 2023, 15 times as much as in 1990 and more than any other country's. FAO puts the United States at 430,000 tonnes. This dataset gives the weedkillers, insecticides and fungicides used in farming in each country since 1990, in tonnes and per hectare of cropland, from the UN's Food and Agriculture Organization (FAO).

Updated annually, after FAO's summer release (see Upkeep). The newest year is 2024, but we mostly quote 2023, as few 2024 figures are official.

## What stands out

- **Brazil passed the US in 2011 and has been first every year since.** Its use peaked at about 800,000 tonnes in 2022.
- **The US total has stayed around 400,000 tonnes since 1990.** The method changed in 2019 (see Caveats).
- **China's use has fallen since 2013.** On FAO's figures it went from 341,000 tonnes to 218,000 in 2023. Its agriculture ministry shows a smaller fall: [17% between 2015 and 2021](https://www.ndrc.gov.cn/fggz/jjmy/zyspqk/202212/t20221227_1344041_ext.html), to 248,000 tonnes.
- **The world uses about twice as much as in 1990**, close to 4 million tonnes a year. Half is weedkillers.
- **Brazil uses 12 kg per hectare of cropland, up from 1 kg in 1990.** It passed the Netherlands, now at 7, in 2019. France uses about 4.

## Data

- `data/summary.csv`: one row per country: the latest figure and the last official one. Start here.
- `data/countries.csv`: one row per country and year, by type of pesticide, with `kg_per_hectare`, `status` and `same_as_year_before`.
- `data/regions.csv`: FAO's totals for the world, continents and country groups. They overlap.

Tonnes are of active ingredient, the chemical that does the work, not the bottled product.

## Caveats

- **Many figures are estimates or repeats.** For 2024, FAO marks 23 of 208 countries as official. Another 32 come from Eurostat's sales database and 72 are estimated from trade. For 92, including Brazil and the US, 2024 just repeats 2023.
- **Two crops a year on the same land count as one hectare.** About [30% of Brazil's cropland](https://theicct.org/wp-content/uploads/2022/01/cover-cropping-biofuel-brazil-jan22.pdf) grows more than one, which raises its figure per hectare.
- **Don't compare US types across 2019.** Since then FAO has worked out the US figures from application rates on listed crops, which leave out cotton. Insecticides drop from 74,000 to 8,000 tonnes that year.
- **Countries measure different things.** Brazil reports sales and Argentina imports. Belgium, Ireland, Switzerland and others include use outside farming. Some figures are converted from the weight of the product.
- **China's series has been reworked.** FAO [cut it by 85%](https://files-faostat.fao.org/production/RP/RP_e_Country_Notes.pdf) in 2022, and splits it by type in the same shares every year. The rise in 2024 looks like a change of source: a [Chinese report](https://en.people.cn/n3/2025/0719/c90000-20342415.html) gives the same 242,000 tonnes and calls it the eighth fall in a row.
- **India's figure is out of date.** FAO has repeated 40,000 tonnes since 2010. India's government [reports 67,000](https://www.downtoearth.org.in/amp/story/agriculture/poisoned-promise-india-among-four-major-contributors-to-global-pesticide-toxicity) for 2024–25.
- **Australia stops in 2017.** New data suggest real use may be three to four times higher. FAO's 2024 world total includes about 230,000 tonnes not shown for any country, probably mostly Australia's.
- **Spain's 2011 rise** comes with a switch from use to sales.
- **Tonnes say nothing about how toxic a pesticide is.**

## Source and licence

Source: FAO. 2026. FAOSTAT: [Pesticides Use](https://www.fao.org/faostat/en/#data/RP) ([country notes](https://files-faostat.fao.org/production/RP/RP_e_Country_Notes.pdf)). Accessed on 23 December 2026. Licence: CC-BY-4.0. The rows used are in [`archive/`](https://github.com/datasets/pesticide-use-by-country/tree/main/archive).

Licence: CC BY 4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en) say its datasets "are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)". Its additional terms rule out using them to promote a company or its products, or suggesting FAO's endorsement. DataHub reshaped the tables; FAO does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/pesticide-use-by-country/blob/main/.github/workflows/update.yml) checks FAO's file on the 11th of each month. The build stops if FAO's file changes shape. To refresh by hand, run `scripts/fetch.py`, then `scripts/build.py`.
