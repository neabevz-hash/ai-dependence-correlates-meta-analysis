# PRISMA 2020 flow diagram of the revised review (Psychiatry Research revision): both database searches
# (2026-10-16 and the update search of 2026-12-14, D10), the reports retrieved for the revision (D12), the R1-R2-R3
# consensus (D11); other methods: citation searching (D2) and the report a reviewer named.
#
# Reads fulltext/prisma_counts_revision.json (fulltext/prisma_revision.py); writes analysis/figures/prisma_revision.{png,pdf,tiff}.
# Drawn at the printed width (190 mm) with 7.4-pt type, so it is not reduced in print (reviewer 4, comment 21). The first-round figure: analysis/prisma.R.
# Run from the repository root: Rscript papers/ai-dependence-correlates/analysis/prisma_revision.R

suppressPackageStartupMessages({
  library(ggplot2)
  library(jsonlite)
})

paper <- "papers/ai-dependence-correlates"
pc <- fromJSON(file.path(paper, "fulltext", "prisma_counts_revision.json"))
fig_dir <- file.path(paper, "analysis", "figures")
dir.create(fig_dir, showWarnings = FALSE, recursive = TRUE)
fmt <- function(x) prettyNum(x, big.mark = ",")

src_txt <- paste0("First search, 16 Oct 2026 (n = ", fmt(pc$records_identified_original), "):\n",
                  "PubMed, Europe PMC, OpenAlex, Semantic Scholar, Crossref, DataCite, OpenAIRE, CORE, instrument citations\n",
                  "Update search, 14 Dec 2026 (n = ", fmt(pc$records_identified_update), "):\n",
                  "same sources plus Scopus, ERIC and attachment terms (per source: Supplement S1)")
excl_names <- c(no_eligible_correlate = "No eligible correlate", E5_design = "Design (review, qualitative, other)",
                E1_no_dependence_measure = "No measure of AI dependence", E4_no_zero_order = "No zero-order association",
                E3_out_of_scope = "Out of scope", suspected_fabricated_data = "Suspected fabricated data", other = "Other")
excl <- unlist(pc$reports_excluded_full_text)
excl <- excl[order(-excl)]
excl_txt <- paste(sprintf("%s (n = %s)", excl_names[names(excl)], fmt(excl)), collapse = "\n")

studies_txt <- sprintf(paste0("Studies included in review (n = %d)\nIndependent samples (n = %d)\n",
                              "Reports of included studies (n = %d)\nSamples in the meta-analysis (n = %d)"),
                       pc$studies_included, pc$samples_included, pc$reports_of_included_studies_total, pc$samples_in_meta_analysis)
sd <- pc$reports_sought_detail
ch <- pc$other_methods_citation_searching
rv <- pc$other_methods_reviewer_suggested
cr <- pc$other_methods_citation_searching_revision
cex <- unlist(ch$reports_excluded)
for (k in names(rv$reports_excluded)) cex[k] <- ifelse(is.na(cex[k]), 0, cex[k]) + rv$reports_excluded[[k]]
for (k in names(cr$reports_excluded)) cex[k] <- ifelse(is.na(cex[k]), 0, cex[k]) + cr$reports_excluded[[k]]
cex <- cex[order(-cex)]
om_included <- ch$reports_included + cr$reports_included + rv$reports_included

# Layout in inches on a canvas one Elsevier full-page column wide (190 mm = 7.48 in), so the type stays at its
# printed size (TS mm = about 7.4 pt; reviewer 4, comment 21). Four columns; every label wrapped to fit its box.
TS <- 2.6
WRAP <- 30
LINE <- 0.118          # inches per line of text at TS
PAD <- 0.10
COLW <- 1.66
COLX <- c(0.42, 2.20, 4.02, 5.80) + COLW / 2   # column centres
wrap <- function(s) paste(unlist(lapply(strsplit(s, "\n", fixed = TRUE)[[1]], function(l) {
  l <- gsub("n = ", "n\u00a0=\u00a0", l, fixed = TRUE)            # keep "n = 123" on one line
  if (l == "") "" else strwrap(l, width = WRAP)
})), collapse = "\n")
nl <- function(s) length(strsplit(s, "\n", fixed = TRUE)[[1]])

lab <- list(
  c1r1 = paste0("Records identified (n = ", fmt(pc$records_identified), "):\n", src_txt),
  c2r1 = paste0("Records removed before screening:\nDuplicate records (n = ", fmt(pc$duplicates_removed),
                ")\nScreened in the first search (n = ", fmt(pc$already_screened_in_original_search),
                ")\nRemoved by automation tools (non-study records, n = ", fmt(pc$removed_by_automation), ")"),
  c1r2 = paste0("Records screened (n = ", fmt(pc$records_screened_title_abstract), ")\nFirst search n = ",
                fmt(pc$records_screened_original), "; update n = ", fmt(pc$records_screened_update)),
  c2r2 = paste0("Records excluded (n = ", fmt(pc$records_excluded_title_abstract), ")"),
  c1r3 = paste0("Reports sought for retrieval (n = ", fmt(pc$reports_sought_for_retrieval), ")\nFirst search n = ",
                fmt(sd$original_search), "; update n = ", fmt(sd$update_search), "; passed by an additional coder n = ",
                fmt(sd$passed_by_a_second_coder_rule_O1)),
  c2r3 = paste0("Reports not retrieved (n = ", fmt(pc$reports_not_retrieved), ")",
                ifelse(pc$reports_awaiting_decision > 0, paste0("\nAwaiting decision (n = ", pc$reports_awaiting_decision, ")"), "")),
  c1r4 = paste0("Reports assessed for eligibility (n = ", fmt(pc$reports_assessed_for_eligibility), ")"),
  c2r4 = paste0("Reports excluded (n = ", fmt(sum(excl)), "):\n", excl_txt),
  c3r1 = paste0("Records from citation searching of included studies and reviews, not in the database set (October n = ",
                fmt(ch$new_works_not_in_main_set), "; December n = 3,665)\nReport named by a reviewer (n = ",
                rv$reports_assessed, ")"),
  c4r1 = paste0("Records not sought: no AI term near a dependence term in title or abstract (n = ",
                fmt(ch$without_exposure_concept_in_title_abstract + 3665 - cr$reports_sought), ")"),
  c3r3 = paste0("Reports sought for retrieval (n = ", fmt(ch$reports_sought + cr$reports_sought + rv$reports_assessed), ")"),
  c4r3 = paste0("Reports not retrieved (n = ", fmt(ch$reports_not_retrieved + cr$reports_not_retrieved), ")",
                ifelse(cr$reports_awaiting_decision > 0, paste0("\nAwaiting decision (n = ", cr$reports_awaiting_decision, ")"), "")),
  c3r4 = paste0("Reports assessed for eligibility (n = ", fmt(ch$reports_assessed + cr$reports_assessed + rv$reports_assessed), ")"),
  c4r4 = paste0("Reports excluded (n = ", fmt(sum(cex)), "):\n",
                paste(sprintf("%s (n = %s)", excl_names[names(cex)], fmt(cex)), collapse = "\n")),
  c3r5 = paste0("Reports of included studies (n = ", om_included, ")"),
  c1r5 = studies_txt)
lab <- lapply(lab, wrap)
h <- vapply(lab, function(s) nl(s) * LINE + PAD, numeric(1))
rowh <- function(r) max(h[grepl(paste0("r", r, "$"), names(h))])
GAP <- 0.30
top <- c()
y <- 0.45                                     # below the column headings
for (r in 1:5) { top[r] <- y; y <- y + rowh(r) + GAP }
H <- y - GAP + 0.1
boxes <- do.call(rbind, lapply(names(lab), function(k) {
  col <- as.integer(substr(k, 2, 2)); r <- as.integer(substr(k, 4, 4))
  data.frame(id = k, x = COLX[col], ytop = top[r], h = h[[k]], label = lab[[k]], stringsAsFactors = FALSE)
}))
boxes$ymid <- boxes$ytop + boxes$h / 2
B <- function(k) boxes[boxes$id == k, ]
down <- function(a, b) data.frame(x = B(a)$x, y = B(a)$ytop + B(a)$h, xend = B(b)$x, yend = B(b)$ytop)
side <- function(a, b) data.frame(x = B(a)$x + COLW / 2, y = B(a)$ymid, xend = B(b)$x - COLW / 2, yend = B(a)$ymid)
arrows <- rbind(down("c1r1", "c1r2"), down("c1r2", "c1r3"), down("c1r3", "c1r4"), down("c1r4", "c1r5"),
                side("c1r1", "c2r1"), side("c1r2", "c2r2"), side("c1r3", "c2r3"), side("c1r4", "c2r4"),
                data.frame(x = B("c3r1")$x, y = B("c3r1")$ytop + B("c3r1")$h, xend = B("c3r3")$x, yend = B("c3r3")$ytop),
                down("c3r3", "c3r4"), down("c3r4", "c3r5"),
                side("c3r1", "c4r1"), side("c3r3", "c4r3"), side("c3r4", "c4r4"),
                data.frame(x = B("c3r5")$x - COLW / 2, y = B("c3r5")$ymid,
                           xend = B("c1r5")$x + COLW / 2, yend = B("c3r5")$ymid))
inc_top <- top[5]
p <- ggplot() +
  geom_rect(data = boxes, aes(xmin = x - COLW / 2, xmax = x + COLW / 2, ymin = -ytop, ymax = -(ytop + h)),
            fill = "white", colour = "black", linewidth = 0.3) +
  geom_text(data = boxes, aes(x = x, y = -ymid, label = label), size = TS, lineheight = 0.95) +
  geom_segment(data = arrows, aes(x = x, y = -y, xend = xend, yend = -yend),
               arrow = arrow(length = unit(0.09, "cm"), type = "closed"), linewidth = 0.3) +
  annotate("text", x = 0.17, y = -c(top[1] + rowh(1) / 2, (top[2] + top[4] + rowh(4)) / 2, top[5] + rowh(5) / 2),
           label = c("Identification", "Screening", "Included"), angle = 90, size = TS + 0.3, fontface = "bold") +
  annotate("text", x = c(mean(COLX[1:2]), mean(COLX[3:4])), y = -0.2,
           label = c("Databases, search engines and instrument citations", "Other methods"), size = TS + 0.3, fontface = "bold") +
  coord_cartesian(xlim = c(0, 7.48), ylim = c(-H, 0), expand = FALSE) +
  theme_void()
W <- 7.48
ggsave(file.path(fig_dir, "prisma_revision.png"), p, width = W, height = H, dpi = 300, bg = "white")
ggsave(file.path(fig_dir, "prisma_revision.pdf"), p, width = W, height = H)
ggsave(file.path(fig_dir, "prisma_revision.tiff"), p, width = W, height = H, dpi = 1000, bg = "white", compression = "lzw")   # line art (Elsevier: 1000 dpi)
cat(sprintf("PRISMA flow diagram -> %s (%.2f x %.2f in, text %.1f pt)\n", fig_dir, W, H, TS * 72.27 / 25.4))
