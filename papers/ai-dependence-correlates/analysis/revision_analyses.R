# Analyses added for the Psychiatry Research revision (2026-12-14; reviewers' items in manuscript/response_pr.md).
# All post hoc. Runs analysis.R first (same data, same models), then writes analysis/results/revision/:
#   sens_without_dai.csv      primary correlates and AI anxiety without the DAI (reviewer 3, item 8)
#   within_sample_types.csv   samples that report the same correlate with scales of two or more types (reviewer 3, item 11)
#   moderators_bh.csv         every estimable univariate moderator test with Benjamini-Hochberg p (reviewer 1; reviewer 4, item 17)
#   small_k.csv               pooled correlates resting on fewer than five samples (reviewer 4, item 9)
#   descriptives.csv          the 120 analysed samples: N, range, regions split, years of data collection (reviewer 4, items 13-14)
#   instrument_use.csv        how often each instrument family was used (reviewer 4, item 20)
#   axis_ratings.csv          the six AXIS items per sample, for the traffic-light plot (reviewer 4, item 18)
#   retrieval_route.csv       primary correlates by how the report was obtained: first round (open access), reports not
#                             retrieved in the first round and obtained for the revision (manual download, authors), update
#                             search (reviewers 1 and 3: does non-retrieval bias the estimates?)
#
# Run from the repository root: Rscript papers/ai-dependence-correlates/analysis/revision_analyses.R

source("papers/ai-dependence-correlates/analysis/analysis.R")
rev_dir <- file.path(res_dir, "revision")
dir.create(rev_dir, showWarnings = FALSE)

# 1. Without the DAI -------------------------------------------------------------------------------------------
sens_dai <- bind_rows(lapply(c(PRIMARY, "ai_anxiety"), function(cn) {
  d <- main |> filter(correlate_construct == cn)
  bind_rows(pool_che(d, "all scales"), pool_che(d |> filter(exposure_family != "DAI"), "without DAI")) |>
    mutate(correlate = cn, dai_samples = n_distinct(d$sample_id[d$exposure_family == "DAI"]), .before = 1)
}))
write_csv(sens_dai, file.path(rev_dir, "sens_without_dai.csv"))

# 2. The same correlate measured with scales of two or more types in one sample --------------------------------
within <- main |>
  group_by(correlate_construct, sample_id) |>
  filter(n_distinct(exposure_type) >= 2) |>
  group_by(correlate_construct, sample_id, study_id, exposure_type) |>
  summarise(n_effects = n(), r_mean = tanh(mean(yi)), families = paste(sort(unique(exposure_family)), collapse = "; "),
            parts = paste(sort(unique(exposure_part)), collapse = "; "), n = first(n_e), .groups = "drop") |>
  arrange(correlate_construct, sample_id, exposure_type)
write_csv(within, file.path(rev_dir, "within_sample_types.csv"))

# 3. Multiplicity of the univariate moderator tests --------------------------------------------------------------
mods <- read_csv(file.path(res_dir, "moderators.csv"), show_col_types = FALSE) |>
  filter(!is.na(p)) |>
  mutate(p_bh = p.adjust(p, method = "BH"), df_denom_below_4 = df_denom < 4, n_tests = n())
write_csv(mods, file.path(rev_dir, "moderators_bh.csv"))

# 4. Pooled estimates on fewer than five samples -----------------------------------------------------------------
write_csv(pooled |> filter(!is.na(r), k_samples < 5) |> select(analysis, role, k_samples, r, ci.lb, ci.ub, pi.lb, pi.ub),
          file.path(rev_dir, "small_k.csv"))

# 5. Descriptives of the analysed samples --------------------------------------------------------------------------
south <- c("PAK", "IND", "LKA", "BGD", "NPL")
analysed <- samples |>
  filter(sample_id %in% main$sample_id) |>
  mutate(country3 = substr(country, 1, 3),
         region3 = case_when(region == "South_Southeast_Asia" & country3 %in% south ~ "South Asia",
                             region == "South_Southeast_Asia" ~ "Southeast Asia",
                             region %in% c("", "NR") ~ "not reported",
                             TRUE ~ region),
         data_year = case_when(grepl("^NR", data_years) | data_years == "" ~ "not reported",
                               TRUE ~ substr(data_years, 1, 4)))
desc <- bind_rows(
  tibble(item = "samples", value = as.character(nrow(analysed))),
  tibble(item = "participants (sum of n)", value = as.character(sum(analysed$n_s, na.rm = TRUE))),
  tibble(item = "n median", value = as.character(median(analysed$n_s, na.rm = TRUE))),
  tibble(item = "n IQR", value = paste(quantile(analysed$n_s, c(.25, .75), na.rm = TRUE), collapse = "-")),
  tibble(item = "n range", value = paste(range(analysed$n_s, na.rm = TRUE), collapse = "-")),
  analysed |> count(region3) |> left_join(analysed |> group_by(region3) |> summarise(N = sum(n_s, na.rm = TRUE)), by = "region3") |>
    transmute(item = paste("region:", region3), value = sprintf("k = %d, N = %d", n, N)),
  analysed |> count(country3) |> filter(country3 %in% c("KOR", "JPN", "TWN", "HKG", "MUL")) |>
    transmute(item = paste("country:", country3), value = as.character(n)),
  analysed |> count(data_year) |> transmute(item = paste("data collected (first year):", data_year), value = as.character(n)),
  analysed |> count(year) |> transmute(item = paste("published:", year), value = as.character(n)))
write_csv(desc, file.path(rev_dir, "descriptives.csv"))
write_csv(analysed |> select(sample_id, region3, n_s), file.path(rev_dir, "analysed_samples.csv"))   # Table 1 (make_tables.py)

# 6. Instrument families --------------------------------------------------------------------------------------------
types_total <- read_csv("papers/ai-dependence-correlates/extraction/instruments.csv", show_col_types = FALSE) |>
  filter(part == "total") |> select(exposure_family = family, type_total = type)
use <- effects |>
  group_by(exposure_family) |>
  summarise(samples = n_distinct(sample_id), studies = n_distinct(study_id), effects_extracted = n(), .groups = "drop") |>
  left_join(main |> count(exposure_family, name = "effects_in_models"), by = "exposure_family") |>
  left_join(types_total, by = "exposure_family") |>
  mutate(ad_hoc = startsWith(exposure_family, "ADHOC_"), effects_in_models = coalesce(effects_in_models, 0L)) |>
  arrange(desc(samples), exposure_family)
write_csv(use, file.path(rev_dir, "instrument_use.csv"))

# 7. AXIS ratings per sample ------------------------------------------------------------------------------------
write_csv(samples |> select(sample_id, study_id, first_author, year, rob_1:rob_6) |>
            mutate(analysed = sample_id %in% main$sample_id),
          file.path(rev_dir, "axis_ratings.csv"))
# 8. Retrieval route ------------------------------------------------------------------------------------------------
first_round <- read_csv("papers/ai-dependence-correlates/forms_2026-10-18/samples.csv", show_col_types = FALSE)$sample_id
route_of <- samples |>
  mutate(main_report = sub("[;,].*$", "", report_ids),
         route = case_when(sample_id %in% first_round ~ "first round",
                           as.integer(substr(main_report, 2, 5)) >= 7000 ~ "update search",
                           TRUE ~ "obtained for the revision")) |>
  select(sample_id, route)
rr <- list()
for (cn in PRIMARY) {
  d <- main |> filter(correlate_construct == cn) |> left_join(route_of, by = "sample_id")
  for (g in c("first round", "obtained for the revision", "update search"))
    rr[[paste(cn, g)]] <- pool_che(d |> filter(route == g), cn) |> mutate(route = g, test_p = NA_real_)
  present <- d |> distinct(sample_id, route) |> count(route) |> filter(n >= MIN_K)
  if (nrow(present) >= 2) {
    dd <- d |> filter(route %in% present$route) |> mutate(type = factor(route))
    f <- tryCatch(fit_che(dd, mods = ~ 0 + type), error = function(e) NULL)
    if (!is.null(f)) {
      wt <- Wald_test(f$m, constraints = constrain_equal(1:nlevels(f$d$type)), vcov = "CR2", cluster = f$d$study_id, test = "HTZ")
      rr[[paste(cn, "test")]] <- tibble(analysis = cn, route = paste("test:", paste(levels(f$d$type), collapse = " / ")),
                                        k_samples = n_distinct(f$d$sample_id), test_p = wt$p_val, df = wt$df_denom)
    }
  }
}
write_csv(bind_rows(rr) |> select(analysis, route, k_samples, r, ci.lb, ci.ub, test_p, df), file.path(rev_dir, "retrieval_route.csv"))
write_csv(route_of |> count(route), file.path(rev_dir, "retrieval_route_samples.csv"))

cat("revision analyses written to", rev_dir, "\n")
