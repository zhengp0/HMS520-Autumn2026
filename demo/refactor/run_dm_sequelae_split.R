# run the diabetes sequelae split for one location
# =================================================
# the run script handles input/output and calls the library functions
library("data.table")
source("lib_dm_sequelae_split.R")
source("masked/get_demographics.R")

# input ---------------------------------------------------------------------
# - age_group_id from get_demographics (gbd_team "epi", gbd_round_id 7)
# - location_id from the command line (commandArgs)
demographics <- get_demographics(gbd_team = "epi", gdb_round_id = 7)
age_group_id <- unlist(demographics$age_group_id, use.names = FALSE)

arguments <- commandArgs(trailingOnly = TRUE)
location_id <- as.numeric(arguments[1])

# output --------------------------------------------------------------------
outdir <- "masked/gbd_2020_test_type2_age_15_plus/"

# compute -------------------------------------------------------------------
# get the t1/t2 prevalence split with get_dm_prev
dm_prev <- get_dm_prev(location_id = location_id, age_group_id = age_group_id)

# save ----------------------------------------------------------------------
# reshape the draws wide and write one csv per modelable entity
# fwrite to save the result
