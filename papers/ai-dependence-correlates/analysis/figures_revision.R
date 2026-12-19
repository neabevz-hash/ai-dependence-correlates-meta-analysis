# Figures added in the Psychiatry Research revision (reviewer 4, comments 18 and 19).
#
# fig4_by_type   - pooled r for each primary correlate by type of AI-dependence scale (T1-T4), with the registered
#                  T1/T2/T3 contrast (CR2 Wald test) where at least two types have k >= 3 samples.
# fig5_axis      - share of samples rated yes / unclear / no on each of the six AXIS items (all included samples).
# figS_axis_traffic_light_1-3 - traffic-light plot: every sample x six AXIS items, in three parts (supplement).
# Run from the repository root after analysis.R: Rscript papers/ai-dependence-correlates/analysis/figures_revision.R
suppressPackageStartupMessages({
  library(ggplot2)
  library(dplyr)
  library(readr)
  library(tidyr)
})
paper <- "papers/ai-dependence-correlates"
res <- file.path(paper, "analysis", "results")
fig_dir <- file.path(paper, "analysis", "figures")
PRIMARY <- c("depression", "anxiety", "stress", "loneliness", "social_anxiety", "self_esteem", "procrastination")
LABEL <- c(depression = "Depression", anxiety = "Anxiety", stress = "Stress", loneliness = "Loneliness",
           social_anxiety = "Social anxiety", self_esteem = "Self-esteem", procrastination = "Procrastination")
TYPES <- c(T1 = "T1 addiction-type", T2 = "T2 functional", T3 = "T3 emotional", T4 = "T4 mixed or unclear")
num2 <- function(v) gsub("-", "\u2212", ifelse(v != 0 & abs(v) < 0.005, sprintf("%.3f", v), sprintf("%.2f", v)))
save3 <- function(p, name, w, h) {
  ggsave(file.path(fig_dir, paste0(name, ".png")), p, width = w, height = h, dpi = 300, bg = "white")
  ggsave(file.path(fig_dir, paste0(name, ".pdf")), p, width = w, height = h, device = cairo_pdf)
  ggsave(file.path(fig_dir, paste0(name, ".tiff")), p, width = w, height = h, dpi = 1000, bg = "white",
         compression = "lzw")
}

# Figure 4 ---------------------------------------------------------------------------------------------------------
bt <- read_csv(file.path(res, "by_type.csv"), show_col_types = FALSE) |>
  filter(analysis %in% PRIMARY, !is.na(r))
tt <- read_csv(file.path(res, "type_tests.csv"), show_col_types = FALSE)
strip <- sapply(PRIMARY, function(cn) {
  t <- tt[tt$correlate == cn, ]
  test <- if (nrow(t) && !is.na(t$p)) sprintf("registered contrast %s: p = %.2f", t$types, t$p) else "registered contrast not estimable"
  sprintf("%s \u2013 %s", LABEL[cn], test)
})
bt <- bt |> mutate(panel = factor(strip[analysis], levels = strip),
                   row = factor(sprintf("%s (k = %d)", TYPES[type], k_samples)),
                   type = factor(type, levels = rev(names(TYPES))))
p4 <- ggplot(bt, aes(y = type)) +
  geom_vline(xintercept = 0, linewidth = 0.3, colour = "grey50") +
  geom_errorbarh(aes(xmin = ci.lb, xmax = ci.ub), height = 0.25, linewidth = 0.5) +
  geom_point(aes(x = r), shape = 15, size = 1.8) +
  geom_text(aes(x = 1.02, label = sprintf("k = %d   %s [%s, %s]", k_samples, num2(r), num2(ci.lb), num2(ci.ub))), hjust = 0, size = 2.3) +
  facet_wrap(~ panel, ncol = 1, scales = "free_y", strip.position = "top") +
  scale_y_discrete(labels = TYPES) +
  scale_x_continuous(limits = c(-1, 1.75), breaks = seq(-1, 1, 0.5), labels = function(x) gsub("-", "\u2212", format(x))) +
  labs(x = "Correlation with AI dependence, r (95% CI)", y = NULL) +
  theme_bw(base_size = 8) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.y = element_blank(),
        strip.background = element_rect(fill = "grey95"), strip.text = element_text(hjust = 0))
save3(p4, "fig4_by_type", 6.5, 8)

# AXIS ---------------------------------------------------------------------------------------------------------------
ITEMS <- c(rob_1 = "1 Probability or census sample", rob_2 = "2 Response rate \u2265 60%",
           rob_3 = "3 Validated AI-dependence measure", rob_4 = "4 Reliability \u2265 .70 in the sample",
           rob_5 = "5 Validated correlate measures", rob_6 = "6 Data-quality screening")
s <- read_csv(file.path(paper, "forms", "samples.csv"), col_types = cols(.default = "c"))
ax <- s |> select(sample_id, first_author, year, starts_with("rob_")) |> select(-any_of("rob_notes")) |>
  pivot_longer(starts_with("rob_"), names_to = "item", values_to = "rating") |>
  mutate(rating = factor(rating, levels = c("yes", "unclear", "no")),
         item = factor(ITEMS[item], levels = rev(ITEMS)))
FILL <- c(yes = "grey85", unclear = "grey55", no = "grey15")
p5 <- ggplot(ax, aes(y = item, fill = rating)) +
  geom_bar(position = position_fill(reverse = TRUE), width = 0.7, colour = "black", linewidth = 0.2) +
  scale_fill_manual(values = FILL, name = NULL) +
  scale_x_continuous(labels = scales::percent, expand = c(0, 0)) +
  labs(x = sprintf("Share of included samples (k = %d)", nrow(s)), y = NULL) +
  theme_bw(base_size = 8) + theme(legend.position = "top", panel.grid = element_blank(), plot.margin = margin(4, 14, 4, 4))
save3(p5, "fig5_axis", 6, 2.6)

ord <- s |> arrange(first_author, year) |> mutate(lab = sprintf("%s %s (%s)", first_author, year, sample_id)) |> pull(lab)
ax <- ax |> mutate(lab = factor(sprintf("%s %s (%s)", first_author, year, sample_id), levels = rev(ord)),
                   short = factor(sub(" .*", "", as.character(item)), levels = as.character(1:6)))
# Traffic-light plot (reviewer 4, comment 18): green yes, yellow unclear, red no; three parts so that each fits a page.
LIGHT <- c(yes = "#3B9A4A", unclear = "#F2C230", no = "#C8352E")
parts <- split(ord, ceiling(seq_along(ord) / ceiling(length(ord) / 3)))
for (i in seq_along(parts)) {
  d <- ax |> filter(as.character(lab) %in% parts[[i]]) |> mutate(lab = droplevels(lab))
  pS <- ggplot(d, aes(x = short, y = lab, fill = rating)) +
    geom_tile(colour = "white", linewidth = 0.4) +
    geom_text(aes(label = c(yes = "+", unclear = "?", no = "\u2212")[as.character(rating)], colour = rating), size = 1.8) +
    scale_fill_manual(values = LIGHT, name = NULL, drop = FALSE, labels = c(yes = "Yes", unclear = "Unclear", no = "No")) +
    scale_colour_manual(values = c(yes = "white", unclear = "black", no = "white"), guide = "none") +
    scale_x_discrete(position = "top") +
    labs(x = "AXIS item: 1 sampling, 2 response, 3 validated AI-dependence measure,\n4 reliability, 5 correlate measures, 6 data quality",
         y = NULL, title = sprintf("Part %d of %d (samples %d\u2013%d of %d, by first author)", i, length(parts),
                                   match(parts[[i]][1], ord), match(tail(parts[[i]], 1), ord), length(ord))) +
    theme_minimal(base_size = 6) + theme(legend.position = "bottom", panel.grid = element_blank(),
                                          axis.title.x = element_text(size = 6), plot.title = element_text(size = 6))
  save3(pS, sprintf("figS_axis_traffic_light_%d", i), 6, 0.08 * length(parts[[i]]) + 1.1)
}
cat("revision figures ->", fig_dir, "\n")
