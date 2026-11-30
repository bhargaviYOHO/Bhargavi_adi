#!/usr/bin/env python
# coding: utf-8

# # List Comprehension vs For Loop
# Comparing execution speed with `%timeit`.
# 

# In[1]:


get_ipython().run_line_magic('timeit', '[x * 2 for x in range(10000)]')

def loop_double(n):
    out = []
    for x in range(n):
        out.append(x * 2)
    return out

get_ipython().run_line_magic('timeit', 'loop_double(10000)')


# # List Comprehension vs For Loop
# Comparing execution speed with `%timeit`.
# 
