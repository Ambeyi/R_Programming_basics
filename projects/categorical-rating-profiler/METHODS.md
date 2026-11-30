# Methods

For each selected categorical feature, exclude rows missing that feature or the rating. Samples are feature-specific. Missing rating and missing feature counts can overlap and should not be added to obtain excluded rows. Empty and whitespace-only strings are missing. Literal `NA` is not treated as missing. Nonblank category labels preserve case and whitespace. Numeric rating values must be finite; invalid nonmissing ratings fail even if a feature is missing.

Group summaries report count, arithmetic mean, median, sample standard deviation (n−1), minimum, maximum and difference from the feature-specific overall mean. Singleton standard deviations are undefined and exported as blank cells.

Eta squared = between-group sum of squares / total sum of squares. Between-group sum of squares is the sum of n_g × (mean_g − overall_mean)². Total sum of squares is the sum of (rating_i − overall_mean)² on the same usable rows. With no total variation or no usable data, eta squared is undefined (blank). A single observed level with nonconstant ratings gives zero.

These are marginal, unadjusted descriptive comparisons. Other attributes may be confounded with the feature being summarised. Repeated ratings by the same participant are counted as separate rows. The tool does not estimate conjoint utilities, fit regression, produce significance tests or establish causal effects. Do not interpret larger eta squared as evidence that changing an attribute will change customer behaviour. Different feature samples also limit direct comparison.

Runtime is O(nf) plus sorting within groups for medians, where n is row count and f is feature count. The CSV is held in memory. Input files are read only; output files are replaced.
