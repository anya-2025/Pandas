#Series

import pandas as pd
import numpy as np
data=np.array(['a','b','c','d'])
s=pd.Series(data)
print(s)

#Series with indexing
import pandas as pd
import numpy as np
data=np.array(['a','b','c','d'])
s=pd.Series(data,index=[100,101,102,103])
print(s)

#Series as Dictionary

import pandas as pd
data={'a':0.,'b':1.,'c':2.}
s=pd.Series(data)
print(s)

#Series with indexing
import pandas as pd
s=pd.Series(5,index=[0,1,2,3])
print(s)
