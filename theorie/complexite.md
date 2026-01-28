Complexité
================

## Lecture des données

``` r
complexite <- read.csv("complexite.csv")
```

## Visualisations

``` r
complexite %>%
  ggplot(aes(x=n, y=count, color=algo, linetype=xp)) + 
  geom_point() + geom_line() +
  theme_minimal() +
  labs(title = "comparaison des complexités théoriques",
       x = "valeur de n",
       y = "nombre d'opérations")
```

![](complexite_files/figure-gfm/unnamed-chunk-2-1.png)<!-- -->

``` r
complexite %>%
  ggplot(aes(x=n, y=count, color=algo, linetype=xp)) + 
  geom_point() + geom_line() +
  facet_wrap(.~algo)
```

![](complexite_files/figure-gfm/unnamed-chunk-3-1.png)<!-- -->

``` r
complexite %>%
  filter(n==max(n)) %>% 
  mutate(label = paste(algo,xp)) %>%
  ggplot(aes(y=reorder(label,n), x=count, fill=algo)) + geom_col(position="dodge") +
  scale_x_log10()
```

![](complexite_files/figure-gfm/unnamed-chunk-4-1.png)<!-- -->
