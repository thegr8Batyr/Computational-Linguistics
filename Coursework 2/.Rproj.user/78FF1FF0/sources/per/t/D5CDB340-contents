# Short explanation of how to combine data
############################################################


# You may first have to create versions of each dataset with consistent variable names,
# e.g. add a variable for variety like AmE etc.
# Once you are happy with the datasets, combine them


# You can select only the relevant columns for your research from each dataset
# data_subset <- data[, c("DepVar", "Year", "Variety", "TextID")]



install.packages("tidyverse")
library ("tidyverse")

evans_raw = EVANS_TCP_Data
evans_doc <- EVANS_TCP_Documentation


evans_data <- left_join(evans_raw, evans_doc, by = "EVANSFileID")

evans_freqdata <- evans_data %>%
  as_tibble()%>%
  select(Hit, DepVar, Year, FileID, EVANSFileID, WordCount, Variety.x)


british_freq <- evans_freqdata %>%
  as_tibble %>%
  filter(Variety.x %in% target_var)





# Check if columnames match 
colnames(britishdata)
colnames(OBdata)
#they dont

# Combine the datasets
britishdata <- british
OBdata <- OldBailey_Data_Richard
all_data <- bind_rows(britishdata, OBdata)
str(all_data)


#saving
install.packages("writexl")
library("writexl")

write_xlsx(all_data, "all_data.xlsx")
