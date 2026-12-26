#~# ORIGINAL

 foo  and  bar

#~# EXPECTED
foo and bar

#~# ORIGINAL

 foo  or  bar

#~# EXPECTED
foo or bar

#~# ORIGINAL

 not  foo

#~# EXPECTED
not foo

#~# ORIGINAL

not(x)

#~# EXPECTED
not(x)

#~# ORIGINAL

not (x)

#~# EXPECTED
not(x)

#~# ORIGINAL

not (x) && y

#~# EXPECTED
not (x) && y

#~# ORIGINAL

not((a, b = 1, 2))

#~# EXPECTED
not((a, b = 1, 2))
