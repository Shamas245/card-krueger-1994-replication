# Replication: Card and Krueger (1994)
### Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania

**Replication by:** Shamas Liaqat  
**Institution:** University of Agriculture Faisalabad  
**Date:** March 2026  
**Language:** Python 3.12  
**Original Paper:** American Economic Review, 84(4), 772–793
## Overview

This repository replicates the core difference-in-differences estimate 
from Card and Krueger (1994), one of the most influential papers in 
labor economics. The paper studies whether New Jersey's 1992 minimum 
wage increase reduced employment in the fast food industry relative 
to Pennsylvania, which did not raise its minimum wage.

The main finding, that employment did not fall and may have slightly 
increased in New Jersey, directly challenged the standard competitive 
labor market prediction and sparked a decades-long debate in economics.
## Identification Strategy

The key challenge in estimating the effect of minimum wages on 
employment is that states which raise minimum wages may differ 
systematically from states that do not. A simple before-after 
comparison of New Jersey would confound the policy effect with 
any other changes happening in New Jersey over the same period.

Card and Krueger solve this using a Difference-in-Differences 
design:

- **Treatment group:** Fast food restaurants in New Jersey
- **Control group:** Fast food restaurants in Pennsylvania
- **Before period:** February 1992 (before wage increase)
- **After period:** November 1992 (after wage increase)
- **Outcome variable:** Full time equivalent employment

The key assumption is parallel trends that without the minimum 
wage increase, employment in New Jersey and Pennsylvania would have 
followed the same trajectory.
## Data

The data comes from two telephone surveys of fast food restaurants 
conducted by Card and Krueger in February and November 1992.

**Sample:** 410 restaurants across New Jersey and Pennsylvania
- New Jersey: 331 restaurants
- Pennsylvania: 79 restaurants

**Clean sample:** 399 restaurants after removing:
- 6 permanently closed restaurants
- 1 restaurant that refused second interview
- 4 restaurants closed for other reasons

**Key variables constructed:**
- FTE1: Full time equivalent employment wave 1
  = EMPFT + (0.5 × EMPPT)
- FTE2: Full time equivalent employment wave 2
  = EMPFT2 + (0.5 × EMPPT2)

**Data access:** See data/README.md for download instructions.
Raw data is not included in this repository.
## Results

### Main DiD Estimate

| Variable | Coefficient | Std Error | P-value |
|----------|-------------|-----------|---------|
| Intercept | 19.99 | 1.335 | 0.000 |
| STATE (NJ) | -2.78 | 1.420 | 0.051 |
| after | -2.22 | 1.209 | 0.066 |
| NJ_after | 2.86 | 1.294 | 0.027 |

Dependent variable: Full time equivalent employment  
Standard errors clustered at restaurant level  
N = 784 observations (399 restaurants × 2 waves)

### Interpretation

The DiD estimate (NJ_after = 2.86) indicates that employment 
in New Jersey increased by 2.86 full time equivalent workers 
per restaurant relative to Pennsylvania after the minimum wage 
increase. This result is statistically significant at the 5% 
level (p = 0.027).

### Comparison With Original Paper

| | Card & Krueger (1994) | This Replication |
|--|----------------------|-----------------|
| DiD estimate | 2.76 | 2.86 |
| Significant | Yes ** | Yes ** |
| Direction | Positive | Positive |
| Sample | 410 | 399 |

The small difference in magnitude is due to sample cleaning, 
I removed 11 restaurants that did not complete both interviews, 
while the original paper retained them.
## Limitations and Methodology Notes

### What This Replication Does
- Replicates the core DiD estimate from Table 3 of the original paper
- Constructs FTE employment following Card and Krueger's methodology
- Applies clustered standard errors at restaurant level
- Cleans sample based on second interview completion status

### What This Replication Does Not Do
- Does not replicate all robustness checks in the original paper
- Does not replicate the wage analysis (Table 4 and beyond)
- Uses slightly different sample cleaning criteria than original authors

### Key Methodological Decision
Standard errors are clustered at the restaurant level because each 
restaurant appears twice in the long format data — once for each 
wave. These two observations are not independent as they share the 
same location, management, and customer base. Clustering corrects 
for this correlation and prevents artificially small standard errors.

### Parallel Trends
The parallel trends assumption — that NJ and PA employment would 
have followed the same trajectory without the minimum wage increase 
— is supported by the geographic proximity and similar industry 
composition of the two states. A formal pre-trend test requires 
additional pre-policy periods which are not available in this dataset.

## How to Reproduce

Step 1: Download data following instructions in data/README.md

Step 2: Install requirements
    pip install -r requirements.txt

Step 3: Run the script
    python scripts/card_krueger.py

Results will be saved to output/results_table.csv

## Citation

Card, D., & Krueger, A. B. (1994). Minimum wages and employment: 
A case study of the fast-food industry in New Jersey and Pennsylvania. 
American Economic Review, 84(4), 772–793.

## License
Code: MIT License — free to use with attribution.
Data: Owned by Card and Krueger. See data/README.md for access.