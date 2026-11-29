import math

def calculate_sample_size(prevalence=0.5,
                          margin_of_error=0.05,
                          z_score=1.96):
    if not 0 < prevalence < 1:
        raise ValueError("Invalid prevalence.")
    if not 0 < margin_of_error < 1:
        raise ValueError("Invalid margin of error.")
    if z_score <= 0:
        raise ValueError("Invalid Z-score.")

    n = (z_score**2 * prevalence *
         (1 - prevalence)) / margin_of_error**2

    return math.ceil(n)


if __name__ == "__main__":
    print("MedResearch Toolkit")
    print("Sample Size Calculator")
    print("Required sample size:",
          calculate_sample_size())
