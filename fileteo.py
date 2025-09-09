data <- read.csv("../../data/NOX-2020-ext.csv", sep="\t")

output_specs <- list(
    file1 = list(columns = c("State.Code", "County.Code", "Site.Num",
"Latitude", "Longitude", "Date.Local", "Time.Local",
"Sample.Measurement", "Method.Type", "Method.Code"), filename = "../../data/NOX-2020.csv"),
    file2 = list(columns = c("County.Code","County.Name"), filename = "../../data/counties.csv"),
    file3 = list(columns = c("State.Code", "State.Name"), filename = "../../data/states.csv"),
    file4 = list(columns = c("Method.Code", "Method.Name"), filename = "../../data/methods.csv"),
    file5 = list(columns = c("Date.Local", "Time.Local", "Sample.Measurement"), filename = "../../data/NOX-2020-resumed.csv")
)

for (current_spec in output_specs) {
    selected_data <- unique(data[, current_spec$columns])
    write.table(selected_data, file=current_spec$filename, sep="\t", na="", row.names = FALSE)
}
