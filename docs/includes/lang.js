// Stay on the same page and section when the reader switches the language: both languages use the
// same paths and anchors, and the Chinese site is in zh/ of the English one.
(function() {
  const base = JSON.parse(document.getElementById("__config").textContent).base
  const root = new URL(base.replace(/\/?$/, "/"), location)
  function change(event) {
    const link = event.target.closest("a.lang-switch")
    if (!link) return
    const other = new URL(link.hreflang === "en" ? "../" : "zh/", root)
    link.href = other + location.pathname.slice(root.pathname.length) + location.hash
    if (event.button || event.ctrlKey || event.metaKey || event.shiftKey) return    // a new tab
    event.preventDefault()
    event.stopPropagation()
    location.href = link.href
  }
  document.addEventListener("click", change, true)
  document.addEventListener("auxclick", change, true)
})()
