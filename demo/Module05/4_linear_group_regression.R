# linear group regression
# =======================
setwd("/Users/zhengp/Documents/teaching/HMS520/Autumn2026/HMS520-Autumn2026/demo/Module05")
source("functions.R")

# load data ---------------------------------------------------------------
dt_iris <- fread("iris.csv")

# plot data ---------------------------------------------------------------
plot_data(dt_iris)

# build model -------------------------------------------------------------
# fit a completely separate lm for each Species:
# - split dt_iris by Species
# - lapply lm over the groups
dt_group <- split(dt_iris, dt_iris$Species)
models <- lapply(
  dt_group,
  function(dt) lm(Sepal.Width ~ Sepal.Length, dt)
)

# predict: add sepal_width_fit within each group (loop over the names),
# then rbindlist the groups back together

for (key in names(dt_group)) {
  dt_group[[key]][, sepal_width_fit := predict(models[[key]], dt_group[[key]])]
}

dt_iris <- rbindlist(dt_group)

# plot fit ----------------------------------------------------------------
# plot_fit_group: compare the lines with the mixed-effects version!
plot_fit_group(dt_iris)

# summarize fit -----------------------------------------------------------
# get_performance: which of the three models (lm, lmer, group lm)
# wins in-sample? out-of-sample?
performance <- get_performance(dt_iris)
