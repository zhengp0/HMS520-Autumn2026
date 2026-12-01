# linear regression
# =================
setwd("/Users/zhengp/Documents/teaching/HMS520/Autumn2026/HMS520-Autumn2026/demo/Module05")
source("functions.R")

# load data ---------------------------------------------------------------
dt_iris <- fread("iris.csv")

# plot data ---------------------------------------------------------------
plot_data(dt_iris)

# build model -------------------------------------------------------------
# fit Sepal.Width ~ Sepal.Length on the TRAINING rows with lm
model <- lm(Sepal.Width ~ Sepal.Length, dt_iris)

# inspect the model: coef, vcov, summary
summary(model)
coef(model)
vcov(model)

# predict: add the column sepal_width_fit (predict on ALL rows)
dt_iris[, sepal_width_fit := predict(model, dt_iris)]

# plot fit ----------------------------------------------------------------
plot_fit(dt_iris)

# summarize fit -----------------------------------------------------------
# get_performance: compare with linear interpolation!

performance <- get_performance(dt_iris)
