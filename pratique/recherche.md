Recherche
================

## Chargement des données

``` r
mesures <- read.csv("mesures.csv")
```

## Analyse en n

``` r
mesures %>%
  ggplot(aes(x=n,y=time,color=algo, group=algo)) + geom_point() + geom_smooth(method="lm") + facet_wrap(.~m, scales="free_y") 
```

    ## `geom_smooth()` using formula = 'y ~ x'

![](recherche_files/figure-gfm/unnamed-chunk-2-1.png)<!-- -->

## Analyse en m

``` r
mesures_m <- read.csv("mesures_m.csv")
mesures_m %>%
  ggplot(aes(x=m,y=time,color=algo, group=algo)) + geom_point() + geom_smooth() + facet_wrap(.~n, scales="free_y") + scale_x_log10()
```

    ## `geom_smooth()` using method = 'loess' and formula = 'y ~ x'

![](recherche_files/figure-gfm/unnamed-chunk-3-1.png)<!-- -->
