# Compare the R functions with results/reference.csv.
# Run from the root of the repository: Rscript R/check.R

source("R/functions.R")
functions <- list(
  emi = emi,
  max_loan = max_loan,
  sip_value = sip_value,
  expected_result = expected_result
)
ref <- read.csv("results/reference.csv")
stopifnot(setequal(unique(ref$`function.`), names(functions)))
for (i in seq_len(nrow(ref))) {
  args <- as.list(as.numeric(strsplit(ref$arguments[i], " ")[[1]]))
  got <- do.call(functions[[ref$`function.`[i]]], args)
  if (abs(got - ref$value[i]) > 1e-9 * max(1, abs(ref$value[i]))) {
    stop("row ", i, ": ", ref$`function.`[i], " gave ", got)
  }
}

cat("R agrees with all", nrow(ref), "reference values\n")
