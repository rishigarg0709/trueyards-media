FB="""Kerala, Karaikudi, Madurai, Thanjavur: the red floor in grandma's house was never a tile.
Red oxide floors were colour mixed into lime, mud or cement, laid on site in one continuous stretch, cured with water and polished by hand with beeswax, rice husk and coconut pith. One Tamil Nadu studio's artisans take 15 to 21 days for a single floor.
Factory-made marble and tiles replaced them, and fewer people learned the craft. Red was never the only colour either: green, yellow and blue were made too.
Did your grandparents' house have one? Which colour?
Educational content, not advice. Sources: The News Minute, The Better India, Asian Age (Jan 2020). Photos: Unsplash."""
TH="""Grandma's red floor was never a tile. How red oxide floors were made:
1. Oxide colour mixed into lime, mud or cement
2. Laid wet on site in one stretch, often day and night
3. Cured with water from the next day
4. Polished by hand: beeswax, rice husk, coconut pith
5. 15 to 21 days of artisan work for one floor (one Tamil Nadu studio)
Then factory tiles and marble took over. Did your family home have one? #redoxide"""
X="""Grandma's red floor was never a tile. Red oxide was colour mixed into lime or cement, laid in one stretch and polished by hand with beeswax, rice husk and coconut pith. One Tamil Nadu studio's artisans take 15 to 21 days per floor."""
LI="""A building material many Indian families grew up on has almost disappeared from new homes.
Red oxide flooring was not a tile: oxide colour was mixed into lime, mud or cement, laid on site in one continuous stretch, water-cured and then polished by hand with beeswax, rice husk and coconut pith. One Tamil Nadu practice reports 15 to 21 days of artisan work per floor.
It was most common in Kerala and the southern belt (Karaikudi, Madurai, Thanjavur). Mass-produced marble and vitrified tiles replaced it, and the shrinking pool of artisans now makes it a premium choice. Architects credit it with keeping rooms a few degrees cooler, an estimate rather than a measured figure.
Which traditional material would you bring back?
Sources: The News Minute, The Better India, Asian Age (Jan 2020). Educational content, not advice. Photos: Unsplash.
#architecture #housing #india"""
for n,t in [('FB',FB),('TH',TH),('X',X),('LI',LI)]:
  assert '—' not in t; print(n,len(t))
