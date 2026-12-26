#~# ORIGINAL heredoc

<<-EOF
  foo
  bar
EOF

#~# EXPECTED
<<-EOF
  foo
  bar
EOF

#~# ORIGINAL heredoc_multiline

foo 1 , <<-EOF , 2
  foo
  bar
EOF

#~# EXPECTED
foo 1, <<-EOF, 2
  foo
  bar
EOF

#~# ORIGINAL heredoc_multiline_2

foo 1 , <<-EOF1 , 2 , <<-EOF2 , 3
  foo
  bar
EOF1
  baz
EOF2

#~# EXPECTED
foo 1, <<-EOF1, 2, <<-EOF2, 3
  foo
  bar
EOF1
  baz
EOF2

#~# ORIGINAL heredoc_multiline_3

foo 1 , <<-EOF1 , 2 , <<-EOF2
  foo
  bar
EOF1
  baz
EOF2

#~# EXPECTED
foo 1, <<-EOF1, 2, <<-EOF2
  foo
  bar
EOF1
  baz
EOF2

#~# ORIGINAL heredoc_inside_method_call

foo(1 , <<-EOF , 2 )
  foo
  bar
EOF

#~# EXPECTED
foo(1, <<-EOF, 2)
  foo
  bar
EOF

#~# ORIGINAL heredoc_with_method_called

<<-EOF.foo
  bar
EOF

#~# EXPECTED
<<-EOF.foo
  bar
EOF

#~# ORIGINAL heredoc_assigned_to_variable

x = <<-EOF.foo
  bar
EOF

#~# EXPECTED
x = <<-EOF.foo
  bar
EOF

#~# ORIGINAL heredoc_assigned_to_multiple_variables

x, y = <<-EOF.foo, 2
  bar
EOF

#~# EXPECTED
x, y = <<-EOF.foo, 2
  bar
EOF

#~# ORIGINAL heredoc_as_method_argument

call <<-EOF.foo, y
  bar
EOF

#~# EXPECTED
call <<-EOF.foo, y
  bar
EOF

#~# ORIGINAL heredoc_as_method_argument_with_brackets

foo(<<-EOF
  foo
  bar
  EOF
  )

#~# EXPECTED
foo(<<-EOF
  foo
  bar
  EOF
)

#~# ORIGINAL heredoc_with_trailing_comment

<<-EOF
  foo
EOF

# comment

#~# EXPECTED
<<-EOF
  foo
EOF

# comment

#~# ORIGINAL heredoc_as_strange_method_argument

foo(<<-EOF)
  bar
EOF

#~# EXPECTED
foo(<<-EOF)
  bar
EOF

#~# ORIGINAL heredoc_with_bizarre_syntax

foo <<-EOF.bar if 1
  x
EOF

#~# EXPECTED
foo <<-EOF.bar if 1
  x
EOF

#~# ORIGINAL heredoc_with_percent

<<-EOF % 1
  bar
EOF

#~# EXPECTED
<<-EOF % 1
  bar
EOF

#~# ORIGINAL heredoc_value_trailing_comma_already_present

{
  content: <<-EOF,
    This is a heredoc
  EOF
}

#~# EXPECTED
{
  content: <<-EOF,
    This is a heredoc
  EOF
}

#~# ORIGINAL heredoc_value_trailing_comma_already_present
#~# trailing_commas: false

{
  content: <<-EOF,
    This is a heredoc
  EOF
}

#~# EXPECTED
{
  content: <<-EOF
    This is a heredoc
  EOF
}

#~# ORIGINAL heredoc_value_trailing_comma_not_present
#~# trailing_commas: false

{
  content: <<-EOF
    This is a heredoc
  EOF
}

#~# EXPECTED
{
  content: <<-EOF
    This is a heredoc
  EOF
}

#~# ORIGINAL heredoc_value_trailing_comma_already_present
#~# trailing_commas: true

{
  content: <<-EOF,
    This is a heredoc
  EOF
}

#~# EXPECTED
{
  content: <<-EOF,
    This is a heredoc
  EOF
}

#~# ORIGINAL heredoc_value_trailing_comma_not_present
#~# trailing_commas: true

{
  content: <<-EOF
    This is a heredoc
  EOF
}

#~# EXPECTED
{
  content: <<-EOF,
    This is a heredoc
  EOF
}

#~# ORIGINAL heredoc_as_hash_value

{1 => <<EOF,
text
EOF
 2 => 3}

#~# EXPECTED
{ 1 => <<EOF,
text
EOF
  2 => 3 }

#~# ORIGINAL heredoc_in_parens

(<<-E
  abc
E
  )

#~# EXPECTED
(<<-E
  abc
E
)

#~# ORIGINAL heredoc_in_parens_following_space_and_command_issue_83

puts  (<<-HELLO
  hello world
HELLO
  )

#~# EXPECTED
puts (<<-HELLO
  hello world
HELLO
)

#~# ORIGINAL heredoc_as_last_arg_trailing_comma_with_extra
#~# trailing_commas: true

foo(
  another_arg: 4,
  content: <<-EOF.trim,
    This is a heredoc
  EOF
)

#~# EXPECTED
foo(
  another_arg: 4,
  content: <<-EOF.trim,
    This is a heredoc
  EOF
)


#~# ORIGINAL heredoc_as_last_arg_trailing_comma
#~# trailing_commas: true

foo(
  another_arg: 4,
  content: <<-EOF,
    This is a heredoc
  EOF
)

#~# EXPECTED
foo(
  another_arg: 4,
  content: <<-EOF,
    This is a heredoc
  EOF
)


#~# ORIGINAL heredoc_as_first_arg_trailing_comma
#~# trailing_commas: true

foo(
  content: <<-EOF,
    This is a heredoc
  EOF
  another_arg: 4,
)

#~# EXPECTED
foo(
  content: <<-EOF,
    This is a heredoc
  EOF
  another_arg: 4,
)


#~# ORIGINAL heredoc_as_last_arg_trailing_comma_without_comma_with_extra
#~# trailing_commas: true

foo(
  another_arg: 4,
  content: <<-EOF.trim
    This is a heredoc
  EOF
)

#~# EXPECTED
foo(
  another_arg: 4,
  content: <<-EOF.trim
    This is a heredoc
  EOF
)

#~# ORIGINAL heredoc_as_last_arg_trailing_comma_without_comma
#~# trailing_commas: true

foo(
  another_arg: 4,
  content: <<-EOF
    This is a heredoc
  EOF
)

#~# EXPECTED
foo(
  another_arg: 4,
  content: <<-EOF
    This is a heredoc
  EOF
)

#~# ORIGINAL heredoc_with_indentation
#~# trailing_commas: true

foo do
  bar(
    output: <<-EOF,
      Dragonlord Kolaghan
      Kolaghan Aspirant
      EOF
    error: <<-EOF
      Trying spelling "kolaghan" in addition to "kolagan"
      EOF
  )
end

#~# EXPECTED
foo do
  bar(
    output: <<-EOF,
      Dragonlord Kolaghan
      Kolaghan Aspirant
      EOF
    error: <<-EOF
      Trying spelling "kolaghan" in addition to "kolagan"
      EOF
  )
end

#~# ORIGINAL heredoc_in_array_with_method_called

[<<-EOF.foo]
  bar
EOF

#~# EXPECTED
[<<-EOF.foo]
  bar
EOF

#~# ORIGINAL heredoc_in_inline_block
foo do <<-EOS
Random text
EOS
end

#~# EXPECTED
foo do <<-EOS
Random text
EOS
end

#~# ORIGINAL heredoc_in_inline_block_command_args
foo do puts <<~EOS  
Random text
EOS
end

#~# EXPECTED
foo do puts <<~EOS
              Random text
            EOS
end

#~# ORIGINAL heredoc_as_last_command_arg_with_comment
foo bar, <<~EOS # comment
  x
EOS
baz

#~# EXPECTED
foo bar, <<~EOS # comment
      x
    EOS
baz

#~# ORIGINAL heredoc_followed_by_closing_paren_of_multiline_call
foo(
  a: 1,
  b: <<-EOF) do |c|
  text
  EOF
  c
end

#~# EXPECTED
foo(
  a: 1,
  b: <<-EOF) do |c|
  text
  EOF
  c
end

#~# ORIGINAL heredoc_followed_by_closing_bracket_of_multiline_array
[
  1,
  <<-EOF]
  text
  EOF

#~# EXPECTED
[
  1,
  <<-EOF]
  text
  EOF

#~# ORIGINAL heredoc_followed_by_closing_paren
(<<-EOF).foo
  text
EOF

#~# EXPECTED
(<<-EOF).foo
  text
EOF
