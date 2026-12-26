#~# ORIGINAL foo

foo

#~# EXPECTED
foo

#~# ORIGINAL

foo()

#~# EXPECTED
foo()

#~# ORIGINAL

foo ()

#~# EXPECTED
foo ()

#~# ORIGINAL

foo(  )

#~# EXPECTED
foo()

#~# ORIGINAL

foo(

 )

#~# EXPECTED
foo()

#~# ORIGINAL

foo(  1  )

#~# EXPECTED
foo(1)

#~# ORIGINAL

foo(  1 ,   2 )

#~# EXPECTED
foo(1, 2)

#~# ORIGINAL

foo  1

#~# EXPECTED
foo 1

#~# ORIGINAL

foo  1,  2

#~# EXPECTED
foo 1, 2

#~# ORIGINAL

foo  1,  *x

#~# EXPECTED
foo 1, *x

#~# ORIGINAL

foo  1,  *x , 2

#~# EXPECTED
foo 1, *x, 2

#~# ORIGINAL

foo  1,  *x , 2 , 3

#~# EXPECTED
foo 1, *x, 2, 3

#~# ORIGINAL

foo  1,  *x , 2 , 3 , *z , *w , 4

#~# EXPECTED
foo 1, *x, 2, 3, *z, *w, 4

#~# ORIGINAL

foo *x

#~# EXPECTED
foo *x

#~# ORIGINAL

foo 1,
  *x

#~# EXPECTED
foo 1,
  *x

#~# ORIGINAL

foo 1,  *x , *y

#~# EXPECTED
foo 1, *x, *y

#~# ORIGINAL

foo 1,  **x

#~# EXPECTED
foo 1, **x

#~# ORIGINAL

foo 1,
 **x

#~# EXPECTED
foo 1,
    **x

#~# ORIGINAL

foo 1,  **x , **y

#~# EXPECTED
foo 1, **x, **y

#~# ORIGINAL

foo 1,  bar:  2 , baz:  3

#~# EXPECTED
foo 1, bar: 2, baz: 3

#~# ORIGINAL

foo 1,
 bar:  2 , baz:  3

#~# EXPECTED
foo 1,
    bar: 2, baz: 3

#~# ORIGINAL

foo 1,
 2

#~# EXPECTED
foo 1,
    2

#~# ORIGINAL

foo(1,
 2)

#~# EXPECTED
foo(1,
    2)

#~# ORIGINAL

foo(
1,
 2)

#~# EXPECTED
foo(
  1,
  2
)

#~# ORIGINAL

foo(
1,
 2,)

#~# EXPECTED
foo(
  1,
  2,
)

#~# ORIGINAL

foo(
1,
 2
)

#~# EXPECTED
foo(
  1,
  2
)

#~# ORIGINAL

begin
 foo(
1,
 2
)
 end

#~# EXPECTED
begin
  foo(
    1,
    2
  )
end

#~# ORIGINAL

begin
 foo(1,
 2
 )
 end

#~# EXPECTED
begin
  foo(1,
      2)
end

#~# ORIGINAL

begin
 foo(1,
 2,
 )
 end

#~# EXPECTED
begin
  foo(1,
      2)
end

#~# ORIGINAL

begin
 foo(
 1,
 2,
 )
 end

#~# EXPECTED
begin
  foo(
    1,
    2,
  )
end

#~# ORIGINAL

begin
 foo(
 1,
 2, )
 end

#~# EXPECTED
begin
  foo(
    1,
    2,
  )
end

#~# ORIGINAL

begin
 foo(
1,
 2)
 end

#~# EXPECTED
begin
  foo(
    1,
    2
  )
end

#~# ORIGINAL

begin
 foo(
1,
 2 # comment
)
 end

#~# EXPECTED
begin
  foo(
    1,
    2 # comment
  )
end

#~# ORIGINAL

foo(bar(
1,
))

#~# EXPECTED
foo(bar(
  1,
))

#~# ORIGINAL

foo(bar(
  1,
  baz(
    2
  )
))

#~# EXPECTED
foo(bar(
  1,
  baz(
    2
  )
))

#~# ORIGINAL

foo &block

#~# EXPECTED
foo &block

#~# ORIGINAL

foo 1 ,  &block

#~# EXPECTED
foo 1, &block

#~# ORIGINAL

foo(1 ,  &block)

#~# EXPECTED
foo(1, &block)

#~# ORIGINAL

x y z

#~# EXPECTED
x y z

#~# ORIGINAL

x y z w, q

#~# EXPECTED
x y z w, q

#~# ORIGINAL

x(*y, &z)

#~# EXPECTED
x(*y, &z)

#~# ORIGINAL

foo \
 1, 2

#~# EXPECTED
foo \
  1, 2

#~# ORIGINAL

a(
*b)

#~# EXPECTED
a(
  *b
)

#~# ORIGINAL

foo(
x: 1,
 y: 2
)

#~# EXPECTED
foo(
  x: 1,
  y: 2,
)

#~# ORIGINAL

foo bar(
  1,
)

#~# EXPECTED
foo bar(
  1,
)

#~# ORIGINAL

foo 1, {
  x: y,
}

#~# EXPECTED
foo 1, {
  x: y,
}

#~# ORIGINAL

foo 1, [
  1,
]

#~# EXPECTED
foo 1, [
  1,
]

#~# ORIGINAL

foo 1, [
  <<-EOF,
  bar
EOF
]

#~# EXPECTED
foo 1, [
  <<-EOF,
  bar
EOF
]

#~# ORIGINAL

foo bar( # foo
  1, # bar
)

#~# EXPECTED
foo bar( # foo
  1, # bar
)

#~# ORIGINAL

foo bar {
  1
}

#~# EXPECTED
foo bar {
  1
}

#~# ORIGINAL

foo x:  1

#~# EXPECTED
foo x: 1

#~# ORIGINAL

foo(
  &block
)

#~# EXPECTED
foo(
  &block
)

#~# ORIGINAL

foo(
  1,
  &block
)

#~# EXPECTED
foo(
  1,
  &block
)

#~# ORIGINAL

foo(& block)

#~# EXPECTED
foo(&block)

#~# ORIGINAL

foo 1, [
      2,
    ]

#~# EXPECTED
foo 1, [
      2,
    ]

#~# ORIGINAL

foo 1, [
  2,
]

#~# EXPECTED
foo 1, [
  2,
]

#~# ORIGINAL

foo bar(
  2
)

#~# EXPECTED
foo bar(
  2
)

#~# ORIGINAL

foo bar(
      2
    )

#~# EXPECTED
foo bar(
      2
    )

#~# ORIGINAL

foo bar {
  2
}

#~# EXPECTED
foo bar {
  2
}

#~# ORIGINAL

foo bar {
      2
    }

#~# EXPECTED
foo bar {
      2
    }

#~# ORIGINAL

foobar 1,
  2

#~# EXPECTED
foobar 1,
  2

#~# ORIGINAL

begin
  foobar 1,
    2
end

#~# EXPECTED
begin
  foobar 1,
    2
end

#~# ORIGINAL

foo([
      1,
    ])

#~# EXPECTED
foo([
      1,
    ])

#~# ORIGINAL

begin
  foo([
        1,
      ])
end

#~# EXPECTED
begin
  foo([
        1,
      ])
end

#~# ORIGINAL

(a b).c([
          1,
        ])

#~# EXPECTED
(a b).c([
          1,
        ])

#~# ORIGINAL

foobar 1,
  "foo
   bar"

#~# EXPECTED
foobar 1,
  "foo
   bar"

#~# ORIGINAL issue_86_1

foo([
      [
        bar
      ]
    ])

#~# EXPECTED
foo([
      [
        bar,
      ],
    ])

#~# ORIGINAL issue_86_2

foo([
      [
        bar,
      ],
    ])

#~# EXPECTED
foo([
      [
        bar,
      ],
    ])

#~# ORIGINAL issue_86_3
#~# trailing_commas: false

foo([
      [
        bar,
      ],
    ])

#~# EXPECTED
foo([
      [
        bar
      ]
    ])

#~# ORIGINAL issue_123_1

foo(
  bar,
*baz,
qux,
raz
)

#~# EXPECTED
foo(
  bar,
  *baz,
  qux,
  raz
)

#~# ORIGINAL issue_123_2

foo(*bar, baz,
  qux)

#~# EXPECTED
foo(*bar, baz,
    qux)

#~# ORIGINAL issue_228
class Foo
  bar(
    :foo,
      *bar,
      :qux,
  )
end

#~# EXPECTED
class Foo
  bar(
    :foo,
    *bar,
    :qux,
  )
end

#~# ORIGINAL issue_228_2
class Foo
  def foo
    bar.bar(
      :foo,
 *bar,
        :qux,
    )
  end
end

#~# EXPECTED
class Foo
  def foo
    bar.bar(
      :foo,
      *bar,
      :qux,
    )
  end
end

#~# ORIGINAL issue_228_3
class Foo
def bar
x = foo.bar(
  a,
  *b,
  c,
  e: f,
)
  end
end

#~# EXPECTED
class Foo
  def bar
    x = foo.bar(
      a,
      *b,
      c,
      e: f,
    )
  end
end

#~# ORIGINAL issue_228_4
class Foo
def bar
bar(
*a,
  *b,
  c,
    d,
)
  end
end

#~# EXPECTED
class Foo
  def bar
    bar(
      *a,
      *b,
      c,
      d,
    )
  end
end

#~# ORIGINAL keyword arguments on the next line after a positional argument (issue 374)

validates :name, presence: true,
  length: { maximum: 10 }

#~# EXPECTED
validates :name, presence: true,
                 length: { maximum: 10 }

#~# ORIGINAL keyword arguments on many lines after a positional argument

class Foo
  has_many :bars, class_name: "Baz", # comment
    foreign_key: :baz_id,
    # another comment
    dependent: :destroy
end

#~# EXPECTED
class Foo
  has_many :bars, class_name: "Baz", # comment
                  foreign_key: :baz_id,
                  # another comment
                  dependent: :destroy
end

#~# ORIGINAL keyword arguments with a hash rocket after a positional argument

foo.bar a, :b => 1,
  :c => 2

#~# EXPECTED
foo.bar a, :b => 1,
           :c => 2

#~# ORIGINAL keyword arguments after a positional argument and before a block

it "works", foo: 1,
  bar: 2 do
  baz
end

#~# EXPECTED
it "works", foo: 1,
            bar: 2 do
  baz
end

#~# ORIGINAL keyword arguments that start on the next line

foo a,
  b: 1,
  c: 2

#~# EXPECTED
foo a,
  b: 1,
  c: 2

#~# ORIGINAL array literal as the last argument with elements on the next line

foo a, [1,
  2]

#~# EXPECTED
foo a, [1,
        2]

#~# ORIGINAL binary operator in the last argument with an operand on the next line

foo a, b &&
  c

#~# EXPECTED
foo a, b &&
       c

#~# ORIGINAL percent array literal on the next line

foo a,
  in: %w(b
         c)

#~# EXPECTED
foo a,
  in: %w(b
         c)

#~# ORIGINAL binary operator in the first argument with an operand on the next line (issue 382)

foo b ||
  c,
  d

#~# EXPECTED
foo b ||
    c,
  d

#~# ORIGINAL binary operator in the first argument with an operand aligned with the first argument

foo b ||
    c,
  d

#~# EXPECTED
foo b ||
    c,
  d

#~# ORIGINAL arithmetic operator in the first argument with an operand on the next line

foo b +
  c,
  d

#~# EXPECTED
foo b +
    c,
  d
