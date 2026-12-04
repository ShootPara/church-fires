// The album uses ordinary links. Arrow keys also turn the page during a lesson.
document.addEventListener('keydown', event => {
  if (event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (event.target.closest('input, textarea, select, [contenteditable], details[open]')) return;
  const direction = { ArrowLeft: 'prev', ArrowRight: 'next' }[event.key];
  if (!direction) return;
  const link = document.querySelector(`.paging [rel="${direction}"]`);
  if (link) {
    event.preventDefault();
    link.click();
  }
});
