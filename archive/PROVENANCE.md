# Provenance

Two CSV files from Japan's Ministry of Finance, retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)` and gzipped. The daily job does not add new copies here; these are the files behind the first version.

| File | URL | sha256 |
|---|---|---|
| jgbcme_all.csv.gz | https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/historical/jgbcme_all.csv | 86c31fcc4dafe042764a6e2739f954e2ccccd53fd315870c9790f01d3f28bbe5 |
| jgbcme.csv.gz | https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme.csv | 2af764dc5c7fa202db3234c342c24ab284e77180f04e244daa1ab3f9376bc52c |

Method, from the ministry's Q&A (https://www.mof.go.jp/english/policy/jgbs/reference/interest_rate/qa.htm): "The semiannual compound interest rate on a constant maturity basis calculated on prevailing prices of fixed income JGBs in the secondary market at the market closing time (3pm) is released." "They are released at 9:30 a.m. on the next business day."

Licence, from the ministry's notice (https://www.mof.go.jp/english/about_mof/notice/index.html): "Public Data License (Version 1.0; PDL 1.0) applies unless any rights are indicated." The licence is Japan's standard one for government data: free use, commercial included, with the source cited and changes stated. Its text (https://www.digital.go.jp/en/resources/open_data/public_data_license_v1.0) says it is "compatible with the Creative Commons Attribution License 4.0" and that the government "permits the user to use “This Content” to which “This Terms of Use” apply in accordance with CC BY". It adds that "numerical data, simple tables, graphs, etc. are not subject to copyright protection". This dataset is CC BY 4.0.

Changes made: the two files joined, dates written as YYYY-MM-DD, "-" left blank, the note at the foot dropped. No yield altered.
