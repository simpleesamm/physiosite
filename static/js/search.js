(function () {
  'use strict';

  const input = document.getElementById('search-input');
  const dropdown = document.getElementById('autocomplete-dropdown');
  const form = document.getElementById('search-form');

  if (!input || !dropdown) return;

  let debounceTimer = null;
  let activeIndex = -1;
  let results = [];

  // ── Fetch & render ──────────────────────────────────────────────────────────

  function fetchResults(query) {
    fetch('/search/autocomplete/?q=' + encodeURIComponent(query))
      .then(function (res) { return res.json(); })
      .then(function (data) {
        results = data;
        renderDropdown(data);
      })
      .catch(function () { hideDropdown(); });
  }

  function renderDropdown(data) {
    dropdown.innerHTML = '';
    activeIndex = -1;

    if (data.length === 0) {
      dropdown.innerHTML =
        '<li class="px-5 py-4 text-sm text-gray-400 text-center">No conditions found for "' +
        escapeHtml(input.value) + '"</li>';
      showDropdown();
      return;
    }

    data.forEach(function (item, idx) {
      const li = document.createElement('li');
      li.setAttribute('role', 'option');
      li.setAttribute('data-url', item.url);
      li.setAttribute('data-index', idx);
      li.className =
        'flex items-center justify-between gap-3 px-5 py-3.5 cursor-pointer ' +
        'hover:bg-brand-50 border-b border-gray-100 last:border-0 transition-colors';

      const left = document.createElement('div');
      left.className = 'flex-1 min-w-0';

      const name = document.createElement('p');
      name.className = 'text-sm font-semibold text-gray-900 truncate';
      name.textContent = item.name;

      const category = document.createElement('p');
      category.className = 'text-xs text-gray-400 truncate';
      category.textContent = item.category;

      left.appendChild(name);
      left.appendChild(category);

      const badge = document.createElement('span');
      badge.className =
        'shrink-0 text-xs px-2 py-0.5 rounded-full bg-brand-50 text-brand-600 font-medium';
      badge.textContent = 'Condition';

      li.appendChild(left);
      li.appendChild(badge);

      li.addEventListener('click', function () {
        window.location.href = item.url;
      });

      dropdown.appendChild(li);
    });

    showDropdown();
  }

  // ── Visibility ──────────────────────────────────────────────────────────────

  function showDropdown() {
    dropdown.classList.remove('hidden');
  }

  function hideDropdown() {
    dropdown.classList.add('hidden');
    activeIndex = -1;
  }

  // ── Keyboard navigation ─────────────────────────────────────────────────────

  function setActive(index) {
    const items = dropdown.querySelectorAll('li[data-url]');
    items.forEach(function (item, i) {
      if (i === index) {
        item.classList.add('bg-brand-50');
      } else {
        item.classList.remove('bg-brand-50');
      }
    });
    activeIndex = index;
  }

  input.addEventListener('keydown', function (e) {
    const items = dropdown.querySelectorAll('li[data-url]');

    if (e.key === 'Escape') {
      hideDropdown();
      return;
    }

    if (e.key === 'ArrowDown') {
      e.preventDefault();
      setActive(Math.min(activeIndex + 1, items.length - 1));
      return;
    }

    if (e.key === 'ArrowUp') {
      e.preventDefault();
      setActive(Math.max(activeIndex - 1, 0));
      return;
    }

    if (e.key === 'Enter') {
      if (activeIndex >= 0 && items[activeIndex]) {
        window.location.href = items[activeIndex].getAttribute('data-url');
      } else if (results.length > 0) {
        window.location.href = results[0].url;
      }
    }
  });

  // ── Input handler ───────────────────────────────────────────────────────────

  input.addEventListener('input', function () {
    clearTimeout(debounceTimer);
    const query = this.value.trim();

    if (query.length < 2) {
      hideDropdown();
      return;
    }

    debounceTimer = setTimeout(function () {
      fetchResults(query);
    }, 280);
  });

  // Close on outside click
  document.addEventListener('click', function (e) {
    const container = document.getElementById('search-container');
    if (container && !container.contains(e.target)) {
      hideDropdown();
    }
  });

  // ── Helpers ─────────────────────────────────────────────────────────────────

  function escapeHtml(str) {
    return str
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }
}());
