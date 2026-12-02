In a new file `project4_nq_open_classification/02_hypotheses_v2.md`, for each of H1, H2, H3,
H4/H4B, H5 write 2-3 lines:
- Do you agree with my verdict (supported / contradicted / untested)? If not, why?
- Does the research change the hypothesis? E.g. H1 says **low** IV, the literature says
  momentum is stronger in **high** vol. Keep it, flip it, or test both regimes? Argue from
  market logic, not from what you hope.
- Which 1-2 gaps from section 3 do you find most worth testing, and why?
'''



H1 - first of all, I've meant that recent IV was low (lower quantiles), which logically takes us to an idea that being outside prior RTH range shows some relatively strong move or a deviation from the current norm, which could mean leading to increased IV soon, increased volatility and/or trend. THat's my idea.
I'm glad it wasn't found in any paper, but IMO it is logical to some extent, and worth checking.

It could be more nuanced to higher/lower than PDC, or however we'd like to define it.
There are also possible traps e.g. there could be a multi-day range and being out of the previosu day range could still mean being in that range, which doesn't look like a true DISCOVERY. We obviously don't want to measure everything, but some context has to be established and/or features in order to find gems between the noise.


Gap 2. - I doubt a concept like that would work, as it feels like a truly directional research, BUT WHO KNOWS - perhaps in a certain context it does work to some extent. It's a fast-track check - I don't believe it myself, but who knows.

Gap 3. - I'd also check previous day close as target/bounce area. And also put it in a context - maybe discovery/range opens as a first thing? Idk, it seems veery, very simple and a concept that is potentially obvious and highly crowded - so I'm not looking for anything really valuable in here, but who knows. Again, IMO there are "simple strategies" that just need to have the right context/features applied to be distinguished from the noise. As certainly the PDH/PDL/PDC ALONE won't work, no way!

Gap 4 - I don't believe in ICT concepts for shit, as these are all bullshit and all crowded concepts with retards trying to "LEARN" things that don't work. But maybe in some specific context SOME of that shit works in a very limited way.

Gap 5. - That makes sense, but also BREAKOUT out of that noise, getting into higher momentum/IV could be a rare context that could give some good trading occasions, these are my ideas about that.


gAP 6. As for post-2020 regime nad all that - Yeah, I'm AWARE of that, and it's probably actually even better. It can be treated as a DISADVANTAGE, yet I'm pretty sure everything that was published and is somehow crowded WILL NOT WORK! Being less stable, difficult to test, not obvious etc. are some features of a strategy/event/context that has logical foundations of working properly.



What is POTENTIALLY interseting from your literature by theme and synced by me:

- first 30min return vs last 30 mins + SOME OTHER features or CONTEXT. I'd also like to compare that on different volatility/IV quantiles, as obviously wwe can easily measure that.
 I'm also wondering whether there is a similar effect between the first 1hr/last 1hr of the week? 

And wondering WHETHER there is some kind of an UNAMBIGUOUS way of defining the direction - you proposed a mechanism with short gamma dealers, yet this seems like a popular concept these days  so that I'm instantly sceptical. However, I'm not saying no to that and perhaps it works in some contexts.

- As for ORB, I'd also consider WRB (range break of the previous week, in a similar way to ORB)


- As for significant intraday reversals - I have a general issue with shorting American indices, so I'd filter it out for longs vs shorts separately for sure. And I'm also pretty sure IF THIS COULD WORK in any context, it would have to be specified, as there's no fucking way it would work in a general scope of things - don't even think about testing such general simple concepts.

What makes logical foundation(s) for such a strategy, OR an element of a bigger strategy to work?
Imo:
- relatively low IV/low volatility during the previous day(S) or equivalent
- perhaps a relatively strong night directional move - price moving in a hollow orderbook environment, a bit artificial environment
- swift, violent directional move, as in continuation and breaking the night extreme towards that move, maybe "GRABBING LIQUIDITY", but it's difficult to define XD -> reversal to normal
+ we'd obviously have to handle the noise of ranging periods, which wouldn't be that obvious.


- As for noise area - it makes a lot of sense on trending markets to only get in as it's breached - it seems logical; It also makes some sense to act in the opposite manner for MR strategies e.g. the noise area is breached - expect return to normal, yet it obviously seems just like another way of defining a Donchian channel, or whatever. We'd just measure deviation from the norm, and these strategies by default are widely known, explored, crowded etc. in their standard form, not a direction I'd pursue without defining proper context.

- As for first-hour range, range day vs trend day, discovery open etc. - these are obviously problematic concepts, as they would vary depending on the current market volatility, first and foremost. It's difficult to define such an opening without being a bit arbitrary and the definition might change as we explore more opens etc.

However, besides using relative metrics like IV, HAR, parkinson returns etc. I was thinking about implementing a set of boolean features like:
- touched open high
- touched open low
- tested pdh
- tested pdl
- tested open
- broken extreme after testing open

etc. etc., and by creating a LOT of these features and using classification methods, MAYBE we'd be able to have some defined RANGES of score for the booleans etc. (10/60 as some kind of open) that would perhaps make sense to use in a specific context or expect a specific price move in that situation. The thing is I'd have to think about many boolean markers/features that really allow to distinguish things. Some of them will also be just a function of volatility etc., but I can't think of another way to define these in a proper, modern way without being too arbitrary, and/or creating definitions that are too wide to actually give us any advantage.


I'd also be interested to ask you to try to proactively THINK of logical consequences of some effects disappearing. It shows that from a "physical" point of view some forces applied pressure based on research papers in order to take advantage of published effects. But I reckon this is a complex system, and every force applied to it may balance one phenomenon, but at the same time, create imbalances in another way. Are there any logical sequences and/or forces that would make sense to appear as a logical consequence of balancing some of the effects that are proven to disappear/die after the birth of AI, as the research got easier?





2.12.2026
Hypothesees:

H1:
- prior range - prior RTH 9:30-16:00, previous day
- check open > PDH and open < PDL separately, as indices generally have an upward drift :)); obviously the idea is that open outside the range that was balance suggests a directional imbalance towards that direction and/or a fake move towards that direction :))
- open = open of the 9:30 bar
- low recent vol = IV in the lowest quartile relevant to the latest 20-50 days
- strong/large gaps also signify RELATIVE (in ATR or open-to-close ratio or whatever, but relative) - probably high quartile of the latest XX-XX days

- I might also expect this to be directional move towards the GAP

H2:
- price touches nearer extreme within 9:45-16:00 - bool
- price touches midpoint within 9:45-16:00 bool
- price touches both extremes within 9:45-16:00 - bool
- if price breaks out any extreme (with a 1h cooldown, so that WE DON'T COUNT EVERY TOUCH as a separate one), it has a relatively high chance to come back to the midpoint - bool
- if price breaks out any extreme (with a 1h cooldown, so that WE DON'T COUNT EVERY TOUCH as a separate one), it has a relatively high chance to come back to the other extreme - bool
- if price breaks out any extreme (with a 1h cooldown, so that WE DON'T COUNT EVERY TOUCH as a separate one), it has a relatively high chance to close within the previous RTH range - bool
- if price breaks out any extreme (with a 1h cooldown, so that WE DON'T COUNT EVERY TOUCH as a separate one), it has a relatively high chance to close within the opening range (9:30-9:45) - bool

H5:
- the logic is that nightly moves are made with low volatility, hollow order book scenario, so they're not AS IMPORTANT as moves during the RTH hours, and they can be corrected
- strong overnight move - based on relative ATR quartile; ATR ratio to the previous RTH session - quartiles; Relative measures based on the last 20-50 days and the previous day as well
- yday close is pretty obvious
- comparison of coming back to that level based on standard volatility noise and with/without that strong overnight move
- worth checking with direction bias - longs vs shorts

H6 (extra):
- expansion out of noise band (pasmo szumu = σ(t) = średni |ruch od otwarcia 09:30| o tej minucie z 14 poprzednich dni. Granice: max(otwarcie, wczorajsze zamknięcie) × (1 + σ) i min(…) × (1 − σ).)  after a CALM open (quantiles), as the market opens in the PREVIOUS day range
- directional expansion?
- mean reversion?

H7 (extra):
- expansion out of noise band (pasmo szumu = σ(t) = średni |ruch od otwarcia 09:30| o tej minucie z 14 poprzednich dni. Granice: max(otwarcie, wczorajsze zamknięcie) × (1 + σ) i min(…) × (1 − σ).)  after a CALM open (quantiles), as the market opens out of yesterday's RTH range
- directional expansion?
- mean reversion?


Shared:
- as for ATRs/IV quantiles, it's worth checking a few different windows, ATR14/ATR 20 as a standard ; IV as a quartile from the lastest 30 sessions

