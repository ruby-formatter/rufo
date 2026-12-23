#~# ORIGINAL

foo.bar 1 do
 end

#~# EXPECTED
foo.bar 1 do
end

#~# ORIGINAL

foo::bar 1 do
 end

#~# EXPECTED
foo::bar 1 do
end

#~# ORIGINAL chained command blocks without arguments on the second call

foo 1 do |x|
x
end.bar do |y|
y
end

#~# EXPECTED
foo 1 do |x|
  x
end.bar do |y|
  y
end

#~# ORIGINAL chained command blocks with parenthesized arguments on the second call

foo 1 do |x|
x
end.bar(2,3) do |y|
y
end

#~# EXPECTED
foo 1 do |x|
  x
end.bar(2, 3) do |y|
  y
end
