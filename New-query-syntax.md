# Query expansion

Expand MW synonyms across term conjunctions, and use quotes to inhibit expansion.

## Current behavior

`"food for humans"` expands to `OBT:000035/food for human`

`food for humans` expands to `OBT:000003/food` `OBT:001804/human`, raw search for the term *for*

## New behaviour

`"food for humans"` does not expand, raw search for the sequence of terms *food*, *for*, and *human*.

`food for humans` expands to `OBT:000035/food for human`

**???** what about `OBT:000003/food` and `OBT:001804/human`? RB says nope.

`food for "humans"` expands to `OBT:000003/food`, raw search for terms *for* and *human*

`"food" for "humans"` does not expand, raw search for terms *food*, *for*, and *human*
