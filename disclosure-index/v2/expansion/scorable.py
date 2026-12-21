PARTIAL={('skye',2009),('skye',2010),('skye',2012),('skye',2013),('skye',2015),('oceanic',2009),('oceanic',2010),('bankphb',2009),('unity',2015),('wema',2013),('wema',2014)}
import docmap
SCORED=sorted(k for k in docmap.P if k not in PARTIAL)
