
# Statistics and Probability Demos in Python

This project demonstrates key concepts in probability, statistics, and data analysis using Python libraries like NumPy, SciPy, and Matplotlib. Each section shows a small example with printed output and/or plots.

---

## Code Overview

### 1. Random Variables and their Statistics

This demo calculates basic statistics of a discrete random variable:

- **Outcomes:** Possible values the variable can take: `[1, 2, 3, 4, 5]`
- **Probabilities:** Probability of each outcome: `[0.1, 0.2, 0.4, 0.2, 0.1]`
- **Expected Value (Mean):** The average value, weighted by probabilities.  
  \[
  E[X] = \sum (x_i \times p_i) = 3.0
  \]
- **Variance:** Measures spread of outcomes around mean.  
  \[
  Var(X) = \sum p_i (x_i - E[X])^2 = 1.2
  \]

**Printed output example:**
```

Outcomes: \[1 2 3 4 5]
Probabilities: \[0.1 0.2 0.4 0.2 0.1]
Expected Value E\[X]: 3.000
Variance Var(X): 1.200

```

---

### 2. Probability Distributions

This part plots the Probability Density Function (PDF) of the **Standard Normal Distribution** (mean 0, std 1):

- `x` values range from -4 to 4.
- PDF calculated using SciPy's `norm.pdf`.
- Prints first few PDF values to verify.

**Plot details:**
- X-axis: values from -4 to 4
- Y-axis: Probability density
- The plot shows the classic bell curve shape.

---

### 3. Markov Chains

Demonstrates how a weather Markov chain evolves over time:

- **States:** Sunny, Cloudy, Rainy
- **Transition matrix:** Probabilities of moving from one state to another.
- **Initial distribution:** Starts at Sunny with 100% probability.
- Prints state probabilities after each day for 5 days.

**Example output:**
```

Initial State Distribution: {'Sunny': 1, 'Cloudy': 0, 'Rainy': 0}
Day 1 State Distribution: {'Sunny': 0.8, 'Cloudy': 0.15, 'Rainy': 0.05}
Day 2 State Distribution: {'Sunny': 0.685, 'Cloudy': 0.225, 'Rainy': 0.09}
...

```

This shows the likelihood of weather conditions evolving over time according to the matrix.

---

### 4. Bayesian Networks

Simple Bayesian network example modeling the probability the grass is wet (`W`):

- Variables: Rain (`R`), Sprinkler (`S`), and Wet Grass (`W`).
- Conditional probabilities given in the example.
- Computes overall probability \( P(W = True) \) by summing over all combinations of Rain and Sprinkler states weighted by their probabilities.

**Output:**
```

Probability that the grass is wet P(W=True): 0.448

```

This means there's about a 44.8% chance the grass is wet considering the modeled conditions.

---

### 5. Sampling Techniques

Demonstrates simple random sampling:

- Population is numbers 1 to 100.
- Randomly select 10 unique samples without replacement.
- Prints the selected sample array.

**Output example:**
```

Random sample of size 10 from population 1-100:
\[14  4 23  8 78 26 68 96 98 77]

```

---

### 6. Hypothesis Testing

Performs a **one-sample t-test**:

- Tests whether sample mean differs significantly from a population mean (50).
- Sample: `[48, 52, 47, 49, 51, 53, 50, 48, 49, 52]`
- Prints sample mean, t-statistic, and p-value.
- Interprets result based on p-value threshold 0.05.

**Example output:**
```

Sample mean: 49.90
T-statistic: -0.156
P-value: 0.879
Fail to reject null hypothesis: no significant difference.

```

Conclusion: No statistically significant difference found between sample mean and population mean.

---

### 7. Regression and Analytic Methods

Linear regression example:

- Creates synthetic data: \( y = 2x + 1 + \text{noise} \)
- Fits a line using SciPy's `linregress`.
- Prints fitted line and \( R^2 \) (coefficient of determination).
- Plots data points and fitted regression line.

**Output:**
```

Fitted line: y = 1.86x + 1.85
R-squared: 0.965

````

Plot shows scatter of points and fitted line closely matching them, indicating a good fit.

---

## How to Run

Run the Python script directly. It will print outputs for all demos, then show two plots side by side:

- Left plot: Normal distribution PDF
- Right plot: Linear regression scatter and fit line

---

## Dependencies

- Python 3.x
- NumPy
- SciPy
- Matplotlib

Install with:

```bash
pip install numpy scipy matplotlib
````

---

## Summary

This project demonstrates:

* Basic random variable stats calculation
* Working with continuous probability distributions
* Markov chain state evolution
* Bayesian network probability computation
* Random sampling techniques
* Hypothesis testing using t-test
* Linear regression with plotting

All together, these build foundational skills in statistics and data analysis in Python.

```

---

If you want, I can generate this as a markdown file for you or help add more detailed math explanations or visuals!
```
