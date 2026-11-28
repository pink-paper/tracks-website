(function () {
  'use strict';
  if (document.documentElement.dataset.languageEntry !== 'auto') return;
  var languages = navigator.languages || [navigator.language || 'en'];
  var choice = languages.map(function (s) { return s.toLowerCase().split('-')[0]; })
    .filter(function (s) { return s === 'en' || s === 'de'; })[0] || 'en';
  var target = new URL(choice + '/', new URL('./', window.location.href));
  target.search = window.location.search;
  target.hash = window.location.hash;
  window.location.replace(target.href);
}());
