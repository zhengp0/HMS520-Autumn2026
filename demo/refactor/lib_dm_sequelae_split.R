# library for the diabetes sequelae split
# ========================================
# functions only -- no top-level computation, no file IO
library("data.table")
source("masked/get_draws.R")

# get_dm_prev: pull the type 1 and parent prevalence draws, reshape them
# long, merge, apply the rules, and return the t1/t2 split
# - keep the modelable entity ids as named default arguments
# - collect the shared get_draws arguments in ONE place (modifyList)
# - write each rule down as a comment:
#   rule 1: prev_dm_parent >= prev_dm_t1
#   rule 2: under age 15, diabetes can only be type 1

get_dm_prev <- function(
  ...,
  gbd_id_dm_parent = 24632,
  gbd_id_dm_t1 = 24633
) {
  gbd_id <- list(
    dm_parent = gbd_id_dm_parent,
    dm_t1 = gbd_id_dm_t1
  )
  default_get_draws_args <- modifyList(
    list(
      gbd_id_type = "modelable_entity_id",
      random_epi = "epi",
      measure_id = 5,
      gbd_round = 7,
      decomp_step = "iterative"
    ),
    list(...)
  )
  draws <- lappy(
    gbd_id,
    function(x) .get_draws(gbd_id = x, default_args = default_get_draws_args)
  )
  
  # reshape t1 and parent prev
  col_names <- colnames(draws[["dm_t1"]])
  col_ids <- col_names[endsWith(col_names, "_id")]
  col_draws <- col_names[startsWith(col_names, "draw_")]
  for (dm_type in names(draws)) {
    draws[[dm_type]] <- melt(
      draws[[dm_type]],
      id.vars = col_ids,
      measure.vars = col_draws,
      variable.name = "draw_id",
      value.name = paste0("prev_", dm_type)
    )
  }
  
  # merge t1 and parent prev
  result <- merge(
    draws[["dm_parent"]],
    draws[["dm_t1"]],
    by = c(col_ids, "draw_id"),
    all = TRUE
  )
  
  # apply the rules
  # rule1: prev_dm_parent >= prev_dm_t1
  result[prev_dm_parent < prev_dm_t1, prev_dm_parent := prev_dm_t1]
  
  # rule2: when it is under 15, it can only be t1
  under_15_age_group_ids <- .get_under_15_age_group_ids()
  result[, prev_dm_t1_ratio := prev_dm_t1 / prev_dm_parent]
  result[age_group_id %in% under_15_age_group_ids, prev_dm_t1_ratio := 1]
  
  # compute t1 and t2
  result[, prev_dm_t1 := prev_dm_t1_ratio * prev_dm_parent]
  result[, prev_dm_t2 := (1 - prev_dm_t1_ratio) * prev_dm_parent]
  
  result
}


# helper: .get_draws -- call get_draws with the shared defaults,
# let ... override them, return a data.table
.get_draws <- function(..., default_args) {
  args <- modifyList(default_args, list(...))
  setDT(do.call(get_draws, args))
}


# helper: .get_under_15_age_group_ids -- the age rule lives in exactly
# one place, with a name that states what it means
.get_under_15_age_group_ids <- function() {
  c(2, 3, 388, 389, 238, 34, 6, 7)
}
