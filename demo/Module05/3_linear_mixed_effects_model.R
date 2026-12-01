# linear mixed effects model
# ==========================
setwd("/Users/zhengp/Documents/teaching/HMS520/Autumn2026/HMS520-Autumn2026/demo/Module05")
source("functions.R")
# install.packages("lme4")
library("lme4")

# load data ---------------------------------------------------------------
dt_iris <- fread("iris.csv")

# plot data ---------------------------------------------------------------
plot_data(dt_iris)

# build model -------------------------------------------------------------
# fit Sepal.Width ~ Sepal.Length with lmer:
# - random intercept by Species: (1 | Species)
# - then let the slope vary too (what is the difference between | and ||?)
model <- lmer(Sepal.Width ~ Sepal.Length + (Sepal.Length || Species), dt_iris)

# inspect the model: coef, vcov, summary
# (what does coef return for a mixed model?)
coef(model)
vcov(model)
summary(model)

# predict: add the column sepal_width_fit
dt_iris[, sepal_width_fit := predict(model, dt_iris)]

# plot fit ----------------------------------------------------------------
# plot_fit_group with one panel per Species (nrow = 3)
plot_fit_group(dt_iris)

# summarize fit -----------------------------------------------------------
# get_performance: compare with linear regression from last time
performance <- get_performance(dt_iris)

