#~# ORIGINAL

  def foo
 end

#~# EXPECTED
def foo
end

#~# ORIGINAL

  def foo ; end

#~# EXPECTED
def foo; end

#~# ORIGINAL

  def foo()
 end

#~# EXPECTED
def foo()
end

#~# ORIGINAL

  def foo() 1 end

#~# EXPECTED
def foo() 1 end

#~# ORIGINAL

  def foo(
 )
 end

#~# EXPECTED
def foo()
end

#~# ORIGINAL

  def foo( x )
 end

#~# EXPECTED
def foo(x)
end

#~# ORIGINAL

  def foo( x , y )
 end

#~# EXPECTED
def foo(x, y)
end

#~# ORIGINAL

  def foo x
 end

#~# EXPECTED
def foo(x)
end

#~# ORIGINAL

  def foo x , y
 end

#~# EXPECTED
def foo(x, y)
end

#~# ORIGINAL

  def foo
 1
 end

#~# EXPECTED
def foo
  1
end

#~# ORIGINAL

  def foo( * x )
 1
 end

#~# EXPECTED
def foo(*x)
  1
end

#~# ORIGINAL

  def foo( a , * x )
 1
 end

#~# EXPECTED
def foo(a, *x)
  1
end

#~# ORIGINAL

  def foo( a , * x, b )
 1
 end

#~# EXPECTED
def foo(a, *x, b)
  1
end

#~# ORIGINAL

  def foo( x  =  1 )
 end

#~# EXPECTED
def foo(x = 1)
end

#~# ORIGINAL

  def foo( x  =  1, * y )
 end

#~# EXPECTED
def foo(x = 1, *y)
end

#~# ORIGINAL

  def foo( & block )
 end

#~# EXPECTED
def foo(&block)
end

#~# ORIGINAL

  def foo( a: , b: )
 end

#~# EXPECTED
def foo(a:, b:)
end

#~# ORIGINAL

  def foo( a: 1 , b: 2  )
 end

#~# EXPECTED
def foo(a: 1, b: 2)
end

#~# ORIGINAL

  def foo( x,
 y )
 end

#~# EXPECTED
def foo(x,
        y)
end

#~# ORIGINAL

  def foo( a: 1,
 b: 2 )
 end

#~# EXPECTED
def foo(a: 1,
        b: 2)
end

#~# ORIGINAL

  def foo(
 x,
 y )
 end

#~# EXPECTED
def foo(
  x,
  y
)
end

#~# ORIGINAL
class MultilineParams
def foo(
a: 1
)
a
end
end

#~# EXPECTED
class MultilineParams
  def foo(
    a: 1
  )
    a
  end
end

#~# ORIGINAL

  def foo( a: 1, &block )
 end

#~# EXPECTED
def foo(a: 1, &block)
end

#~# ORIGINAL

  def foo( a: 1,
 &block )
 end

#~# EXPECTED
def foo(a: 1,
        &block)
end

#~# ORIGINAL

  def foo(*)
 end

#~# EXPECTED
def foo(*)
end

#~# ORIGINAL

  def foo(**)
 end

#~# EXPECTED
def foo(**)
end

#~# ORIGINAL

def `(cmd)
end

#~# EXPECTED
def `(cmd)
end

#~# ORIGINAL

module_function def foo
  1
end

#~# EXPECTED
module_function def foo
  1
end

#~# ORIGINAL

private def foo
  1
end

#~# EXPECTED
private def foo
  1
end

#~# ORIGINAL

some class Foo
  1
end

#~# EXPECTED
some class Foo
  1
end

#~# ORIGINAL

def foo; 1; end
def bar; 2; end

#~# EXPECTED
def foo; 1; end
def bar; 2; end

#~# ORIGINAL

def foo; 1; end

def bar; 2; end

#~# EXPECTED
def foo; 1; end

def bar; 2; end

#~# ORIGINAL multi_inline_definitions

def foo; end; def bar; end

#~# EXPECTED
def foo; end
def bar; end

#~# ORIGINAL  multi_inline_definitions_2

def foo; 1 end; def bar; 2 end

#~# EXPECTED
def foo; 1 end
def bar; 2 end

#~# ORIGINAL  multi_inline_definitions_with_comment

def a;1 end;def b;2 end;def c;3 end # comment

#~# EXPECTED
def a; 1 end
def b; 2 end
def c; 3 end # comment

#~# ORIGINAL  no_keywords_accepted
def foo(*args, **nil)
end

#~# EXPECTED
def foo(*args, **nil)
end

#~# ORIGINAL  forward_args
def foo(...)
  p(...)
end

#~# EXPECTED
def foo(...)
  p(...)
end

#~# ORIGINAL  partial_forward_args
def foo(a,    ...)
  p(...)
end

#~# EXPECTED
def foo(a, ...)
  p(...)
end

#~# ORIGINAL issue_331
def foo a:
  a
end

#~# EXPECTED
def foo(a:)
  a
end

#~# ORIGINAL one_line_def_with_unary_operator_body
def foo(x) !x end
def bar(x)    -x end
def baz() ::A end

#~# EXPECTED
def foo(x) !x end
def bar(x) -x end
def baz() ::A end

#~# ORIGINAL paren_less_def_with_double_splat
def foo **kw
  1
end

def bar a, **kw # comment
  2
end

#~# EXPECTED
def foo(**kw)
  1
end

def bar(a, **kw) # comment
  2
end
