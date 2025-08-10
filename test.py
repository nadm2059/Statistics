import numpy as np                           # Import NumPy library for numerical operations
import scipy.stats as stats                  # Import statistical functions from SciPy
import matplotlib.pyplot as plt             # Import matplotlib for plotting graphs

# 1. Random Variables and their Statistics
def random_variable_demo():
    print("\n--- Random Variables and their Statistics ---")   # Print section header
    
    # Define possible outcomes of the random variable
    outcomes = np.array([1, 2, 3, 4, 5])
    
    # Define probabilities associated with each outcome
    probabilities = np.array([0.1, 0.2, 0.4, 0.2, 0.1])
    
    # Calculate expected value as sum of outcome * probability
    expected_value = np.sum(outcomes * probabilities)
    
    # Calculate variance as sum of probability * squared difference from expected value
    variance = np.sum(probabilities * (outcomes - expected_value) ** 2)
    
    # Print outcomes array
    print(f"Outcomes: {outcomes}")
    
    # Print probabilities array
    print(f"Probabilities: {probabilities}")
    
    # Print expected value rounded to 3 decimals
    print(f"Expected Value E[X]: {expected_value:.3f}")
    
    # Print variance rounded to 3 decimals
    print(f"Variance Var(X): {variance:.3f}")

# 2. Probability Distributions
def probability_distribution_demo(ax):
    print("\n--- Probability Distributions ---")             # Print section header
    
    # Set mean (mu) and standard deviation (sigma) for normal distribution
    mu, sigma = 0, 1
    
    # Create 100 equally spaced points between -4 and 4 for x-axis
    x = np.linspace(-4, 4, 100)
    
    # Calculate PDF values of the normal distribution at each x
    pdf = stats.norm.pdf(x, mu, sigma)
    
    # Print first 5 PDF values as a sample
    print("Normal Distribution PDF values for x around 0 with sigma=1:")
    print(pdf[:5], "...")
    
    # Plot the PDF curve on the provided axes
    ax.plot(x, pdf, label='N(0,1) PDF')
    
    # Set the plot title
    ax.set_title("Normal Distribution PDF")
    
    # Label the x-axis
    ax.set_xlabel("x")
    
    # Label the y-axis
    ax.set_ylabel("Probability Density")
    
    # Show legend on the plot
    ax.legend()

# 3. Markov Chains
def markov_chain_demo():
    print("\n--- Markov Chains ---")                          # Print section header
    
    # Define the list of weather states
    states = ['Sunny', 'Cloudy', 'Rainy']
    
    # Define transition probability matrix for state changes
    transition_matrix = np.array([
        [0.8, 0.15, 0.05],    # Probabilities from Sunny to Sunny, Cloudy, Rainy
        [0.2, 0.6, 0.2],      # Probabilities from Cloudy to Sunny, Cloudy, Rainy
        [0.3, 0.3, 0.4]       # Probabilities from Rainy to Sunny, Cloudy, Rainy
    ])
    
    # Set initial state distribution: 100% chance of Sunny on day 0
    state_dist = np.array([1, 0, 0])
    
    # Print initial distribution with state names mapped to probabilities
    print(f"Initial State Distribution: {dict(zip(states, state_dist))}")
    
    # Iterate through days 1 to 5
    for day in range(1, 6):
        # Multiply current distribution by transition matrix to get next day distribution
        state_dist = state_dist.dot(transition_matrix)
        
        # Print the new state distribution rounded to 3 decimals, mapped to state names
        print(f"Day {day} State Distribution: {dict(zip(states, state_dist.round(3)))}")

# 4. Bayesian Networks
def bayesian_network_demo():
    print("\n--- Bayesian Networks ---")                     # Print section header
    
    # Define probability of rain
    p_rain = 0.2
    
    # Define probability sprinkler is on given rain
    p_sprinkler_given_rain = 0.01
    
    # Define probability sprinkler is on given no rain
    p_sprinkler_given_no_rain = 0.4
    
    # Define probability grass is wet given sprinkler and rain status (as dictionary)
    p_wet_given_s_r = {
        (True, True): 0.99,    # sprinkler=True, rain=True
        (True, False): 0.9,    # sprinkler=True, rain=False
        (False, True): 0.8,    # sprinkler=False, rain=True
        (False, False): 0.0    # sprinkler=False, rain=False
    }
    
    # Initialize total probability of wet grass to 0
    p_wet = 0
    
    # Loop over rain status True and False
    for rain in [True, False]:
        # Assign probability of rain or no rain
        p_r = p_rain if rain else (1 - p_rain)
        
        # Loop over sprinkler status True and False
        for sprinkler in [True, False]:
            # Assign probability sprinkler is on given rain status
            p_s = p_sprinkler_given_rain if rain else p_sprinkler_given_no_rain
            
            # If sprinkler is off, use complement probability
            if not sprinkler:
                p_s = 1 - p_s
            
            # Probability grass is wet given sprinkler and rain
            p_w = p_wet_given_s_r[(sprinkler, rain)]
            
            # Add weighted probability to total
            p_wet += p_r * p_s * p_w
    
    # Print total probability that grass is wet
    print(f"Probability that the grass is wet P(W=True): {p_wet:.3f}")

# 5. Sampling Techniques
def sampling_demo():
    print("\n--- Sampling Techniques ---")                   # Print section header
    
    # Define population from 1 to 100
    population = np.arange(1, 101)
    
    # Define sample size to draw
    sample_size = 10
    
    # Randomly sample 10 unique elements from the population
    sample = np.random.choice(population, size=sample_size, replace=False)
    
    # Print sample info
    print(f"Random sample of size {sample_size} from population 1-100:")
    
    # Print the actual sample values
    print(sample)

# 6. Hypothesis Testing
def hypothesis_testing_demo():
    print("\n--- Hypothesis Testing ---")                    # Print section header
    
    # Define population mean for null hypothesis
    population_mean = 50
    
    # Define sample data points
    sample = np.array([48, 52, 47, 49, 51, 53, 50, 48, 49, 52])
    
    # Perform one-sample t-test comparing sample mean to population mean
    t_stat, p_value = stats.ttest_1samp(sample, population_mean)
    
    # Print sample mean rounded to 2 decimals
    print(f"Sample mean: {sample.mean():.2f}")
    
    # Print t-statistic rounded to 3 decimals
    print(f"T-statistic: {t_stat:.3f}")
    
    # Print p-value rounded to 3 decimals
    print(f"P-value: {p_value:.3f}")
    
    # Interpret result: reject null if p < 0.05, else fail to reject
    if p_value < 0.05:
        print("Reject null hypothesis: sample mean is significantly different.")
    else:
        print("Fail to reject null hypothesis: no significant difference.")

# 7. Regression and Analytic Methods
def regression_demo(ax):
    print("\n--- Regression and Analytic Methods ---")        # Print section header
    
    # Seed random number generator for reproducibility
    np.random.seed(0)
    
    # Create 50 evenly spaced x values from 0 to 10
    x = np.linspace(0, 10, 50)
    
    # Create y values based on a line with noise: y = 2x + 1 + noise
    y = 2 * x + 1 + np.random.normal(0, 1, x.shape)
    
    # Perform linear regression to fit line y = slope*x + intercept
    slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
    
    # Print fitted line equation
    print(f"Fitted line: y = {slope:.2f}x + {intercept:.2f}")
    
    # Print coefficient of determination R-squared value
    print(f"R-squared: {r_value**2:.3f}")
    
    # Plot scatter points of data on provided axes
    ax.scatter(x, y, label='Data points')
    
    # Plot fitted regression line in red on the same axes
    ax.plot(x, slope*x + intercept, color='red', label='Fitted line')
    
    # Set plot title
    ax.set_title('Linear Regression Example')
    
    # Label x-axis
    ax.set_xlabel('x')
    
    # Label y-axis
    ax.set_ylabel('y')
    
    # Add legend to plot
    ax.legend()

# Main: run all demos when script is executed directly
if __name__ == "__main__":
    random_variable_demo()           # Run random variables demo with print output
    markov_chain_demo()              # Run markov chain demo with print output
    bayesian_network_demo()          # Run bayesian network demo with print output
    sampling_demo()                  # Run sampling demo with print output
    hypothesis_testing_demo()        # Run hypothesis testing demo with print output

    # Create figure with 1 row, 2 columns of subplots and set figure size
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    probability_distribution_demo(ax1)  # Plot probability distribution on first subplot
    regression_demo(ax2)                 # Plot regression demo on second subplot
    
    plt.tight_layout()                   # Adjust subplot layout for spacing
    plt.show()                          # Display the plots and pause program until closed


