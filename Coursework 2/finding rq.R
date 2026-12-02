library ("tidyverse")
library ("")
#working with data
#fitting a mdoel syntax:

#voice to depvar 
voice_depvar <- all_data %>%
  as_tibble()%>%
  select(Hit, DepVar, Voice)%>%
  filter(DepVar != "NA")%>%
  mutate(
    DepVar = factor(DepVar),
    Voice = factor(Voice))


fit <- glm(DepVar ~ Voice, family = poisson, data = voice_depvar)
