"""One-off patch: adds the portion calculator, savings calculator, pet club and discount ticket scripts to assets/theme.js."""
import os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = 'assets/theme.js'
t = open(p, encoding='utf-8').read()
js = r'''
  /* ---------- Paw & Parcel: portion calculator (RER = 70 x kg^0.75 x life-stage factor) ---------- */
  class PortionCalc extends HTMLElement {
    connectedCallback() {
      this.kcal = Number(this.dataset.kcal) || 0;
      this.cup = Number(this.dataset.cup) || 0;
      this.meals = Number(this.dataset.meals) || 2;
      this.unit = this.dataset.unit === 'lb' ? 'lb' : 'kg';
      this.weight = $('[data-pcalc-weight]', this);
      this.stage = $('[data-pcalc-stage]', this);
      $$('[data-pcalc-unit]', this).forEach((b) => b.addEventListener('click', () => this.setUnit(b.dataset.pcalcUnit)));
      $$('[data-pcalc-pet]', this).forEach((r) => r.addEventListener('change', () => this.setPet(r.value)));
      this.addEventListener('input', () => this.calc());
      this.addEventListener('change', () => this.calc());
      $('[data-pcalc-form]', this)?.addEventListener('submit', (e) => e.preventDefault());
      this.calc();
    }
    setUnit(u) {
      if (u === this.unit) return;
      const v = Number(this.weight.value) || 0;
      this.weight.value = v ? (u === 'lb' ? v * 2.2046 : v / 2.2046).toFixed(1) : '';
      this.unit = u;
      $$('[data-pcalc-unit]', this).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.pcalcUnit === u)));
      this.calc();
    }
    setPet(pet) {
      let first = null;
      $$('option', this.stage).forEach((o) => {
        const on = o.dataset.for === pet;
        o.hidden = !on; o.disabled = !on;
        if (on && !first) first = o;
      });
      if (first) this.stage.value = first.value;
      this.calc();
    }
    calc() {
      const raw = Number(this.weight.value);
      const kg = this.unit === 'lb' ? raw / 2.2046 : raw;
      const set = (sel, v) => { const el = $(sel, this); if (el) el.textContent = v; };
      if (!kg || kg <= 0 || !this.kcal) { ['[data-pcalc-grams]', '[data-pcalc-kcal]', '[data-pcalc-cups]', '[data-pcalc-meal]'].forEach((s) => set(s, '—')); return; }
      const daily = 70 * Math.pow(kg, 0.75) * Number(this.stage.value || 1.6);
      const grams = (daily / this.kcal) * 100;
      set('[data-pcalc-grams]', Math.round(grams));
      set('[data-pcalc-kcal]', Math.round(daily));
      if (this.cup) set('[data-pcalc-cups]', (grams / this.cup).toFixed(1));
      set('[data-pcalc-meal]', Math.round(grams / this.meals));
    }
  }
  define('portion-calc', PortionCalc);

  /* ---------- Paw & Parcel: subscription savings calculator ---------- */
  class SavingsCalc extends HTMLElement {
    connectedCallback() {
      this.pct = Number(this.dataset.pct) || 0;
      this.range = $('[data-scalc-spend]', this);
      this.addEventListener('input', () => this.calc());
      this.addEventListener('change', () => this.calc());
      this.calc();
    }
    calc() {
      const spend = Number(this.range.value) * 100;
      const weeks = Number($('[data-scalc-weeks]:checked', this)?.value || 4);
      const parcels = Math.floor(52 / weeks);
      const per = Math.round(spend * this.pct / 100);
      const set = (sel, v) => { const el = $(sel, this); if (el) el.textContent = v; };
      set('[data-scalc-spend-out]', formatMoney(spend));
      set('[data-scalc-parcel]', formatMoney(per));
      set('[data-scalc-count]', parcels);
      set('[data-scalc-year]', formatMoney(per * parcels));
      const fill = ((this.range.value - this.range.min) / (this.range.max - this.range.min)) * 100;
      this.range.style.setProperty('--fill', `${fill}%`);
    }
  }
  define('savings-calc', SavingsCalc);

  /* ---------- Paw & Parcel: pet club → customer tags ---------- */
  document.addEventListener('submit', (e) => {
    const form = e.target.closest('[data-pet-club]');
    if (!form) return;
    const tags = ['newsletter', 'pet-club'];
    const type = $('[data-club-type]:checked', form)?.value;
    if (type) tags.push(`pet:${type}`);
    const name = ($('[data-club-name]', form)?.value || '').replace(/[,:]/g, ' ').trim().slice(0, 30);
    if (name) tags.push(`pet-name:${name}`);
    const month = $('[data-club-month]', form)?.value;
    if (month) tags.push(`birthday:${month}`);
    const input = $('[data-club-tags]', form);
    if (input) input.value = tags.join(', ');
  }, true);

  /* ---------- Paw & Parcel: discount ticket copy button ---------- */
  class CodeTicket extends HTMLElement {
    connectedCallback() {
      $('[data-ticket-copy]', this)?.addEventListener('click', async () => {
        const code = $('[data-ticket-code]', this);
        const label = $('[data-ticket-label]', this);
        if (!code) return;
        let ok = false;
        try { await navigator.clipboard.writeText(code.textContent.trim()); ok = true; }
        catch (e) {
          const r = document.createRange(); r.selectNodeContents(code);
          const sel = getSelection(); sel.removeAllRanges(); sel.addRange(r);
        }
        if (ok && label) {
          const prev = label.textContent;
          label.textContent = this.dataset.copied || prev;
          this.classList.add('is-copied');
          setTimeout(() => { label.textContent = prev; this.classList.remove('is-copied'); }, 1800);
        }
      });
    }
  }
  define('code-ticket', CodeTicket);
'''
marker = "  /* ---------- Quote slider ---------- */"
assert marker in t
if 'class PortionCalc' not in t:
    t = t.replace(marker, js.lstrip('\n') + '\n' + marker, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)

c = 'assets/theme.css'
t = open(c, encoding='utf-8').read()
t = t.replace('bundle-builder, subscribe-save, quote-slider { display: block; }', 'bundle-builder, subscribe-save, quote-slider, portion-calc, savings-calc, code-ticket { display: block; }')
open(c, 'w', encoding='utf-8', newline='\n').write(t)
print('ok')
