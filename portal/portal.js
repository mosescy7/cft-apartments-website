/* CFT portal prototype. Everything here is a front-end demo with sample data:
   no login, no real payment, nothing is saved or sent to a server. */
(function () {
  'use strict';

  var WA_NUMBER = '250788750184';               // CFT WhatsApp line (same as the website)
  var RULE = { feePct: 5, dueDay: 5 };          // SAMPLE late-fee rule: replace with the contract terms
  var TENANT = { name: 'Aline U.', unit: 'Apartment 16', estate: 'Inganji Estate', rent: 350000 };  // sample
  var RENT_ROLL = [                             // sample rows; unit names follow the website
    { unit: 'Apartment 13', tenant: 'Eric N.',  rent: 300000, paidDay: 2,    method: 'MoMo' },
    { unit: 'Apartment 14', tenant: 'Grace M.', rent: 300000, paidDay: 4,    method: 'Bank' },
    { unit: 'Apartment 16', tenant: 'Aline U.', rent: 350000, paidDay: null, method: '' },
    { unit: 'Apartment 18', tenant: 'Diane I.', rent: 350000, paidDay: 1,    method: 'MoMo' },
    { unit: 'Apartment 19', tenant: 'Patrick H.', rent: 400000, paidDay: 5,  method: 'MoMo' },
    { unit: 'Shop 9',       tenant: 'Jean K.',  rent: 280000, paidDay: null, method: '' }
  ];

  var now = new Date();
  var month = now.toLocaleString('en-GB', { month: 'long' });
  var year = now.getFullYear();

  function money(n) { return Math.round(n).toLocaleString('en-US') + ' RWF'; }
  function nth(n) { var s = ['th', 'st', 'nd', 'rd'], v = n % 100; return n + (s[(v - 20) % 10] || s[v] || s[0]); }
  function $(sel) { return document.querySelector(sel); }
  function all(sel) { return Array.prototype.slice.call(document.querySelectorAll(sel)); }
  function bind(map) {
    Object.keys(map).forEach(function (k) {
      all('[data-bind="' + k + '"]').forEach(function (el) { el.textContent = map[k]; });
    });
  }
  function store(key, val) {
    try {
      if (val === undefined) return sessionStorage.getItem(key);
      sessionStorage.setItem(key, val);
    } catch (e) { return null; }
  }

  /* The late-fee rule: a flat percentage of the month's rent once the due day has passed. */
  function owed(rent, rule, onDay) {
    var daysLate = Math.max(0, onDay - rule.dueDay);
    var fee = daysLate > 0 ? Math.round(rent * rule.feePct / 100) : 0;
    return { daysLate: daysLate, fee: fee, total: rent + fee };
  }

  function waLink(text, number) {
    return 'https://wa.me/' + (number || '') + '?text=' + encodeURIComponent(text);
  }

  /* ---------- shared tenant numbers ---------- */
  var o = owed(TENANT.rent, RULE, now.getDate());
  var paid = store('cftDemoPaid') === month + year;
  var status = paid ? 'Paid'
    : o.daysLate > 0 ? o.daysLate + (o.daysLate === 1 ? ' day late' : ' days late')
    : now.getDate() === RULE.dueDay ? 'Due today'
    : 'Due in ' + (RULE.dueDay - now.getDate()) + ' days';
  var endDate = new Date(year, 11, 31);
  bind({
    name: TENANT.name, unit: TENANT.unit, estate: TENANT.estate,
    month: month, rent: money(TENANT.rent), feePct: RULE.feePct + '%', dueDay: nth(RULE.dueDay),
    fee: money(o.fee), total: money(paid ? 0 : o.total), payTotal: money(o.total), status: status,
    daysLeft: Math.max(0, Math.ceil((endDate - now) / 86400000)), year: year
  });
  all('[data-chip]').forEach(function (el) {
    el.className = 'chip' + (paid ? ' paid' : o.daysLate > 0 ? ' late' : '');
  });
  all('[data-fee-row]').forEach(function (el) { el.hidden = paid || o.fee === 0; });
  all('[data-unpaid]').forEach(function (el) { el.hidden = paid; });
  all('[data-paid]').forEach(function (el) { el.hidden = !paid; });
  all('[data-wa-chat]').forEach(function (el) {
    el.href = waLink('Hello CFT, this is ' + TENANT.name + ' from ' + TENANT.unit + '.', WA_NUMBER);
  });

  /* ---------- pay.html: simulated MTN MoMo flow ---------- */
  var payForm = $('#pay-form');
  if (payForm) {
    payForm.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var num = $('#momo').value.replace(/\s+/g, '');
      var err = $('#pay-error');
      if (!/^07[2389]\d{7}$/.test(num)) {
        err.textContent = 'Enter a 10-digit number starting with 07, for example 0788 123 456.';
        err.hidden = false;
        return;
      }
      err.hidden = true;
      $('#pay-btn').disabled = true;
      var steps = all('#pay-steps li');
      var i = 0;
      (function next() {
        steps.forEach(function (li, idx) {
          li.className = idx < i ? 'done' : idx === i ? 'active' : '';
        });
        if (i < steps.length) { i += 1; setTimeout(next, 1300); return; }
        store('cftDemoPaid', month + year);
        bind({ ref: 'DEMO-' + String(now.getTime()).slice(-6), paidTo: num });
        $('#receipt').hidden = false;
        $('#receipt').scrollIntoView({ behavior: 'smooth', block: 'center' });
      })();
    });
  }

  /* ---------- issue.html: photos and a local-only issue list ---------- */
  var issueForm = $('#issue-form');
  if (issueForm) {
    var photoInput = $('#photos');
    var preview = $('#photo-preview');
    var count = 0;
    photoInput.addEventListener('change', function () {
      Array.prototype.forEach.call(photoInput.files, function (file) {
        if (!/^image\//.test(file.type)) return;
        var img = document.createElement('img');
        img.src = URL.createObjectURL(file);
        img.alt = 'Photo ' + (count += 1) + ' of the issue';
        preview.insertBefore(img, preview.lastElementChild);
      });
    });
    function issueText() {
      return 'Issue at ' + TENANT.unit + ' (' + $('#category').value + '): ' + $('#desc').value.trim();
    }
    issueForm.addEventListener('submit', function (ev) {
      ev.preventDefault();
      if (!$('#desc').value.trim()) { $('#desc').focus(); return; }
      var card = document.createElement('div');
      card.className = 'p-card';
      var head = document.createElement('div');
      head.className = 'p-row';
      var title = document.createElement('strong');
      title.textContent = $('#category').value + ': ' + $('#desc').value.trim();
      var chip = document.createElement('span');
      chip.className = 'chip late';
      chip.textContent = 'Reported';
      head.appendChild(title); head.appendChild(chip);
      var meta = document.createElement('div');
      meta.className = 'muted';
      meta.textContent = 'Just now · ' + count + (count === 1 ? ' photo' : ' photos') + ' · demo only, not sent';
      card.appendChild(head); card.appendChild(meta);
      $('#issue-list').prepend(card);
      issueForm.reset();
      all('#photo-preview img').forEach(function (img) { img.remove(); });
      count = 0;
    });
    $('#issue-wa').addEventListener('click', function () {
      this.href = waLink(issueText(), WA_NUMBER);
    });
  }

  /* ---------- admin.html: rent roll with automatic late fees ---------- */
  var roll = $('#rent-roll');
  if (roll) {
    var render = function () {
      var rule = {
        feePct: Math.max(0, parseFloat($('#fee-pct').value) || 0),
        dueDay: Math.min(28, Math.max(1, parseInt($('#due-day').value, 10) || 1))
      };
      var collected = 0, expected = 0, overdue = 0, fees = 0;
      roll.textContent = '';
      RENT_ROLL.forEach(function (r) {
        var isPaid = r.paidDay !== null;
        var d = owed(r.rent, rule, isPaid ? r.paidDay : now.getDate());
        expected += r.rent;
        if (isPaid) collected += d.total;
        if (!isPaid && d.daysLate > 0) { overdue += 1; fees += d.fee; }
        var tr = document.createElement('tr');
        function cell(text, cls) {
          var td = document.createElement('td');
          if (cls) td.className = cls;
          td.textContent = text;
          tr.appendChild(td);
          return td;
        }
        cell(r.unit).style.fontWeight = '600';
        cell(r.tenant);
        cell(money(r.rent), 'num');
        cell(d.fee ? money(d.fee) : '0', 'num' + (d.fee ? ' late' : ''));
        var st = cell('');
        var chip = document.createElement('span');
        chip.className = 'chip' + (isPaid ? ' paid' : d.daysLate > 0 ? ' late' : '');
        chip.textContent = isPaid ? 'Paid ' + r.paidDay + ' ' + month.slice(0, 3) + ' · ' + r.method
          : d.daysLate > 0 ? d.daysLate + (d.daysLate === 1 ? ' day late' : ' days late')
          : 'Not yet due';
        st.appendChild(chip);
        var act = cell('');
        var a = document.createElement('a');
        a.className = 'link';
        if (isPaid) {
          a.href = '#rent'; a.textContent = 'Receipt';
        } else {
          a.target = '_blank'; a.rel = 'noopener';
          a.textContent = 'Remind on WhatsApp';
          a.href = waLink('Hello ' + r.tenant + ', ' + month + ' rent for ' + r.unit + ' is ' + money(r.rent) +
            (d.fee ? ' plus a ' + rule.feePct + '% late fee of ' + money(d.fee) + '. Total due: ' + money(d.total) + '.'
                   : ', due on the ' + nth(rule.dueDay) + '.') + ' Thank you, CFT.');
        }
        act.appendChild(a);
        roll.appendChild(tr);
      });
      bind({
        kCollected: money(collected), kExpected: 'of ' + money(expected) + ' expected',
        kOverdue: overdue + (overdue === 1 ? ' tenant' : ' tenants'), kFees: money(fees) + ' in late fees',
        ruleText: rule.feePct + '% of the monthly rent, added after the ' + nth(rule.dueDay)
      });
    };
    $('#fee-pct').addEventListener('input', render);
    $('#due-day').addEventListener('input', render);
    render();
  }
})();
