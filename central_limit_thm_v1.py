import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(layout='wide')

st.title("Central Limit Theorem Simulation")
with st.sidebar:
    shape = st.selectbox(label = "Choose the shape of the raw population", options =["U-Shaped","Right-Skewed","Bimodal"])
    num_sims = st.slider("Number of Simulations", min_value = 1, max_value = 10000, value = 500)
    samp_size = st.slider("Sample Size", min_value = 1, max_value = 1000, value = 200)

sz = 10000


rng = np.random.default_rng(23)

def get_population(shape, sz):


    if shape == "U-Shaped":
        return 100 + 500*rng.beta(0.23, 0.23, size=sz)

    elif shape == "Right-Skewed":
        return 100 + 500*rng.exponential(scale = 1, size =sz)

    elif shape == "Bimodal":
        peak1  = rng.normal(loc=200, scale = 10, size=sz//2)
        peak2 = rng.normal(loc=350, scale = 15, size=sz//2)
        return np.concatenate([peak1, peak2])

fig, axs = plt.subplots(2,1, figsize = (17, 10))

population = get_population(shape, sz)
pop_mean = np.mean(population)


def caliberation():
    pop_stdev = np.std(population)
    matrix = rng.choice(population,size = (num_sims, samp_size))
    means = matrix.mean(axis=1)

    lower = means-(1.645*pop_stdev)/samp_size**0.5
    upper = means+(1.645*pop_stdev)/samp_size**0.5

    res_bool = (pop_mean >= lower)  & (pop_mean <= upper)

    counts_bar, bins_bar = np.histogram(means, bins=35, density=True)

    return np.sum(res_bool), counts_bar, bins_bar

hit, counts_bar, bins_bar = caliberation()

counts_raw, bins_raw = np.histogram(population, bins=35, density=True)
axs[0].stairs(counts_raw,bins_raw, label = "Distribution of Raw Population", color = "#32a879", fill=True)
axs[1].stairs(counts_bar,bins_bar, label = "Distribution of Sampled Means", color = "#0564a8", fill=True)

axs[0].set_xlabel("Data Intervals")
axs[0].set_ylabel("Probability Density")
axs[0].axvline(x = pop_mean, color = "black", label = "Population Mean")
axs[0].spines['top'].set_visible(False)
axs[0].spines['right'].set_visible(False)
axs[0].grid(True, linestyle = '--', alpha = 0.5)
axs[0].set_axisbelow(True)

axs[1].set_xlabel("Data Intervals")
axs[1].set_ylabel("Probability Density")
axs[1].axvline(x = pop_mean, color = "black", label = "Population Mean")
axs[1].spines['top'].set_visible(False)
axs[1].spines['right'].set_visible(False)
axs[1].grid(True, linestyle = '--', alpha = 0.5)
axs[1].set_axisbelow(True)

axs[0].legend()
axs[1].legend()

st.pyplot(fig)
plt.close(fig)

with st.expander("Introduction"):
    st.write("**Basic Concept**")
    st.write("The first graph shows the distribution of values of some random dataset. The y-axis is not probability. It is the probability density. This way, the area under the curve between two points gives the probability that you select a number between those two points. The total area under the curve is thus 1.")
    st.write("The Central Limit Theorem states that if we take repeated samples of a population, take the average of those samples and plot the distribution, the resultant distribution approaches a normal (bell curve) distribution as the sample size increases. A sample size of at least 30 is normally quoted as a general rule of thumb to reach an accurate approximatin. It is also known as the Gaussian Distribution")
    st.write("With each sample we can construct a confidence interval to estimate between which two values the population mean will lie. A 90% confidence interval is constructed here via a process that will capture the population mean in 90% of the samples used.")
    st.write("The above simulation computes the interval from each sample, with 90% confidence that the true population mean will lie within it. It then actually counts how many times the actual population mean did indeed fall within these computed confidence intervals - demonstrating the Central Limit Theorem. You will notice that about 90% of the time the true population mean does indeed fall within the confidence intervals. Importantly, each confidence interaval **does not** have a 90% chance of catching the population mean between its interval. There is a difference.")

with st.sidebar:
    st.metric(label = "Actual Percentage of times true mean fell within the 90% confidence interval of sampled mean:",value=f"{(hit/num_sims)*100:.2f}%", delta = f'{-90+(hit/num_sims)*100:.2f}%')


    
