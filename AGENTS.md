# General
- Write commit messages and code comments in English.
- Run tests with `bundle exec rake`.
- Support every minor version of Ruby >= 3.0 (the `ruby_version` matrix in `.github/workflows/ci.yml`).
- Fix bugs test first: add a failing test that reproduces the bug, then fix the code.
- Before opening a pull request, make sure all tests pass on every supported Ruby minor version.

# Formatter tests (`.rb.spec`)
Formatting rules are tested with input/expected pairs in
`spec/lib/rufo/formatter_source_specs/*.rb.spec`, not plain RSpec
(version-specific ones go in `3.0/`, `3.1/`, `3.2/`). See the top of
`spec/lib/rufo/formatter_spec.rb` for the parser.

    #~# ORIGINAL optional name
    #~# indent_size: 4        (optional formatter options)
    <input>

    #~# EXPECTED
    <expected output>

Pitfalls:
- Names may contain only letters, digits, spaces and `()`. Anything else is eval'd as options and breaks.
- Input whitespace is kept as is. Expected output is normalized to no trailing whitespace plus one newline.
- Each case also checks idempotency: formatting the output again must not change it.
