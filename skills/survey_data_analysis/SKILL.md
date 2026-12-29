# Survey Data Analysis

Most questionnaire chapters go wrong before any statistic is computed:
reverse-scored items never reversed, invalid responses deleted by feel,
a single Cronbach's alpha reported for a multi-dimension scale, and a
regression run on variables whose measurement was never checked. This
skill is the order of operations that keeps the analysis defensible —
codebook first, cleaning rules written before results are seen,
measurement quality before hypothesis tests, and every number traceable
back to a raw response file that was never edited in place.

## When to use

Analysing collected questionnaire data for a thesis, course paper or
user study: cleaning responses, reliability and validity checks,
descriptive statistics, group differences, correlation, regression, or
deciding whether the data can support the hypotheses at all. For
designing or pretesting the questionnaire itself, use
`survey_questionnaire_pretest` first; this skill starts once real
responses exist. Simulated data may be used to test the analysis code,
but it is labelled as simulation and never enters the reported results.

## Inputs to collect first

- The raw export (CSV/XLSX) exactly as downloaded, plus the final
  questionnaire wording and the version respondents actually saw
- A codebook: every item mapped to its dimension, its scale range,
  whether it is reverse-scored, and which items are demographics,
  screeners or attention checks rather than scale items
- The hypotheses or research questions, stated before analysis, so
  tests are chosen to answer them instead of fishing for significance
- Any exclusion rules already promised in the proposal (minimum
  completion time, failed attention check, out-of-scope respondents)
- The tool available (SPSS, R, Python, Excel) and the reporting style
  the institution expects

## Workflow

1. **Freeze the raw file and work on a copy.** Record the export date,
   the response count and the file hash if available. Every cleaning
   step happens in a script or a documented copy, so any number in the
   report can be regenerated from the raw export on request.
2. **Write exclusion rules before looking at results.** Decide in
   advance what counts as invalid: failed attention check, completion
   time below a stated floor, straight-lining across a whole grid,
   duplicate submissions, respondents outside the target population.
   Apply the rules mechanically, count how many each rule removed, and
   report the flow from collected to valid responses. Deleting cases
   after seeing that they weaken a result is not cleaning.
3. **Recode from the codebook, then verify.** Reverse-score the flagged
   items, convert text labels to the numeric codes in the codebook,
   and set out-of-range values to missing rather than guessing. Spot
   check a handful of rows by hand against the raw export; a silent
   off-by-one in recoding invalidates everything downstream.
4. **Describe before testing.** Report sample composition, per-item
   means, standard deviations, missing counts and floor/ceiling
   effects. A dimension whose items all sit at the scale maximum
   cannot correlate with anything, and finding that here is cheaper
   than finding it in the regression table.
5. **Check reliability per dimension, not per questionnaire.** Compute
   Cronbach's alpha (and item-total correlations) separately for each
   dimension in the codebook. A single alpha over unlike constructs
   proves nothing. If alpha is low, inspect the weakest item before
   deleting it, and report any deletion with the alpha before and
   after — never delete items one by one until alpha looks good
   without saying so.
6. **Check validity at the level the design allows.** For exploratory
   work, report KMO and Bartlett's test, then whether the factor
   structure roughly matches the intended dimensions. Do not present
   an exploratory factor analysis on the same small sample as
   confirmatory proof of the scale, and do not run factor analysis at
   all when the sample is far below roughly five to ten responses per
   item — say the sample is too small instead.
7. **Match the test to the question and the variable types.** Two
   groups: t-test or Mann-Whitney. Several groups: ANOVA or
   Kruskal-Wallis, with a named post-hoc correction. Association:
   Pearson for roughly linear interval data, Spearman otherwise.
   Prediction with controls: multiple regression. Check the
   assumptions each test carries (normality of residuals, variance
   homogeneity, multicollinearity via VIF) and switch to the robust
   alternative when they fail, rather than reporting the p-value and
   ignoring the violation.
8. **Report effect sizes and intervals, not only p-values.** Every
   test ships with its effect size (Cohen's d, eta-squared, r, adjusted
   R-squared, standardised beta) and, where the tool gives one, a
   confidence interval. With a large sample almost everything is
   "significant"; the effect size is what tells the reader whether it
   matters. State the alpha level and any multiple-comparison
   correction before the results, not after.
9. **Treat mediation and moderation claims with suspicion.** A
   significant regression path is not evidence of a causal mechanism
   in cross-sectional survey data. If mediation is tested, use a
   bootstrap confidence interval for the indirect effect and write the
   conclusion as association consistent with the model, not proof of
   it.
10. **Write results in the order the reader needs.** Sample and valid
    count, measurement quality (reliability, validity), descriptives,
    then hypothesis tests one by one, each with the statistic, degrees
    of freedom, p-value, effect size and a one-sentence interpretation
    tied back to the hypothesis. Non-significant results are reported
    with the same detail as significant ones.

## Pitfalls

- Reporting one alpha for the whole questionnaire, or alpha for a
  two-item dimension without noting how unstable it is
- Forgetting reverse-scored items, then concluding the dimension is
  unreliable when the coding was wrong
- Treating a five-point Likert item as continuous in one test and
  categorical in the next, whichever gives the smaller p-value
- Running stepwise regression and presenting the surviving variables
  as a theory-driven model
- Deleting outliers or "invalid" responses until a hypothesis turns
  significant, without a pre-written rule
- Copying numbers from the statistics output into the text by hand
  without a second check; transposed digits survive proofreading
- Presenting simulated or pilot responses mixed into the real dataset
  to reach a rounder sample size

## Executable implementation

This repository ships the workflow as a runnable engine:
`tools/survey_analyze.py` (Python standard library only, offline). It
reads a survey export CSV (UTF-8 or GB18030) plus a JSON codebook
config — dimension-to-item mapping, scale labels, reverse items,
missing-option labels such as "无法判断", group variables and the
regression model — and writes the cleaned dataset, a per-response
cleaning log, every result table as CSV, and a single-file Chinese
HTML report with three-line tables, interpretation sentences, methods
and limitations. Cleaning rules, per-dimension reliability, KMO /
Bartlett / exploratory factor analysis with sample-size degradation,
correlations with confidence intervals, OLS regression with VIF and
residual checks, and Welch t / ANOVA group differences with effect
sizes are all implemented from scratch, and every analysis reports
its actual n. See `docs/survey-analysis.md` for the full config
example and output list:

```bash
python3 tools/survey_analyze.py data.csv --config config.json --out report/
```

## Deliverable

A reproducible analysis pack: the untouched raw export, the codebook,
the cleaning log (rules applied and counts removed per rule), the
analysis script or saved output, and a results section containing the
sample flow, per-dimension reliability, validity checks, descriptives
and one fully reported test per hypothesis with effect sizes — plus a
short limitations note naming what the sample size and design cannot
support.

## Checks

- Raw export untouched; every reported number regenerable from it
- Exclusion rules written before results were seen, removals counted per rule
- Reverse-scored items recoded and spot-checked against the raw file
- Alpha reported per dimension; item deletions disclosed with before/after values
- Test choice matches variable types; assumptions checked or robust alternative used
- Effect sizes and intervals reported alongside p-values; non-significant results included
- No simulated, pilot or fabricated responses in the analysed data
