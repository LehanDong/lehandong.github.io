document.querySelectorAll('[data-filter]').forEach(button=>{button.addEventListener('click',()=>{document.querySelectorAll('[data-filter]').forEach(b=>{b.classList.toggle('active',b===button);b.setAttribute('aria-pressed',String(b===button))});document.querySelectorAll('.paper').forEach(p=>{p.hidden=button.dataset.filter!=='all'&&p.dataset.kind!==button.dataset.filter})})});
document.querySelector('.news-photo.gate')?.addEventListener('click', () => document.getElementById('gate-view').showModal());
document.querySelectorAll('.paper-tools button[aria-controls]').forEach(button => {
  button.addEventListener('click', () => {
    const body = document.getElementById(button.getAttribute('aria-controls'));
    body.hidden = !body.hidden;
    button.setAttribute('aria-expanded', String(!body.hidden));
  });
});
