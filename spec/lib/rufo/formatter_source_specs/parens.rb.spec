#~# ORIGINAL

  ( 1 )

#~# EXPECTED
(1)

#~# ORIGINAL

  ( 1 ; 2 )

#~# EXPECTED
(1; 2)

#~# ORIGINAL
a = (
    # foo
    true
  )

#~# EXPECTED
a = (
  # foo
  true)

#~# ORIGINAL comment in empty parens
a = (
  # foo
)

#~# EXPECTED
a = (
  # foo
)

#~# ORIGINAL comments in empty call parens
foo(
  # foo
  # bar
)

#~# EXPECTED
foo(
  # foo
  # bar
)
