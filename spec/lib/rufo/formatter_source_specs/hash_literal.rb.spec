#~# ORIGINAL

 { }

#~# EXPECTED
{}

#~# ORIGINAL

 {:foo   =>   1 }

#~# EXPECTED
{ :foo => 1 }

#~# ORIGINAL

 {:foo   =>   1}

#~# EXPECTED
{ :foo => 1 }

#~# ORIGINAL

 { :foo   =>   1 }

#~# EXPECTED
{ :foo => 1 }

#~# ORIGINAL

 { :foo   =>   1 , 2  =>  3  }

#~# EXPECTED
{ :foo => 1, 2 => 3 }

#~# ORIGINAL

 {
 :foo   =>   1 ,
 2  =>  3  }

#~# EXPECTED
{
  :foo => 1,
  2 => 3,
}

#~# ORIGINAL

 { **x }

#~# EXPECTED
{ **x }

#~# ORIGINAL

 {foo:  1}

#~# EXPECTED
{ foo: 1 }

#~# ORIGINAL

 { foo:  1 }

#~# EXPECTED
{ foo: 1 }

#~# ORIGINAL

 { :foo   =>
  1 }

#~# EXPECTED
{ :foo => 1 }

#~# ORIGINAL

 { "foo": 1 }

#~# EXPECTED
{ "foo": 1 }

#~# ORIGINAL

 { "foo #{ 2 }": 1 }

#~# EXPECTED
{ "foo #{2}": 1 }

#~# ORIGINAL

 { :"one two"  => 3 }

#~# EXPECTED
{ :"one two" => 3 }

#~# ORIGINAL

 { foo:  1,
   bar: 2 }

#~# EXPECTED
{ foo: 1,
  bar: 2 }

#~# ORIGINAL

{foo: 1,  bar: 2}

#~# EXPECTED
{ foo: 1, bar: 2 }

#~# ORIGINAL

{1 =>
   2}

#~# EXPECTED
{ 1 => 2 }

#~# ORIGINAL

{ 1 => {} }

#~# EXPECTED
{ 1 => {} }

#~# ORIGINAL

{1 => { }}

#~# EXPECTED
{ 1 => {} }

#~# ORIGINAL

{
1 => { }}

#~# EXPECTED
{
  1 => {},
}


#~# ORIGINAL

{ 1 => 2
}

#~# EXPECTED
{ 1 => 2 }

#~# ORIGINAL
{ "" => 2 }

#~# EXPECTED
{ "" => 2 }

#~# ORIGINAL
{
  :'' => 5,
}

#~# EXPECTED
{
  :'' => 5,
}

#~# ORIGINAL issue_327
    {
      foo: "bar",
      bar: "foo",
    }

#~# EXPECTED
{
  foo: "bar",
  bar: "foo",
}

#~# ORIGINAL issue_311
foo %i[
  bar
], kwarg: {
  # TODO
}

#~# EXPECTED
foo %i[
      bar
    ], kwarg: {
         # TODO
       }

#~# ORIGINAL
a = {
  # foo
  # bar
}

#~# EXPECTED
a = {
  # foo
  # bar
}
