// Sorts the tables of a page when the reader clicks on a column header.
// From the documentation of Material for MkDocs, Copyright (c) 2016-2025 Martin Donath, MIT License.
// See THIRD_PARTY_NOTICES.md in the repository.
document$.subscribe(function() {
  var tables = document.querySelectorAll("article table:not([class])")
  tables.forEach(function(table) {
    new Tablesort(table)
  })
})
