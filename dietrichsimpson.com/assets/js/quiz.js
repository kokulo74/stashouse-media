(function () {
  var root = document.querySelector('[data-quiz]');
  if (!root) return;

  // Results use the service copy from the website copy doc.
  var SERVICES = {
    brand: { title: 'Brand & campaign strategy', tint: 'lavender', desc: 'Campaign planning, messaging, and media for organizations that need a clear message and a plan to get it in front of the right people.' },
    web: { title: 'Website build/rebuild', tint: 'sky', desc: 'Websites that are clear, maintained, and usable on desktop and mobile \u2014 from a new build to a rebuild of what you have.' },
    systems: { title: 'Communications systems', tint: 'mint', desc: 'Email, SMS, web, and app working as one system, so the message stays consistent and the tools stay in order.' }
  };

  var QUESTIONS = [
    {
      q: 'What brings you here?',
      options: [
        { label: 'We need a clearer message or a campaign plan', score: { brand: 2 } },
        { label: 'We need a website built or rebuilt', score: { web: 2 } },
        { label: 'Our email, SMS, web, and app feel disconnected', score: { systems: 2 } },
        { label: 'Not sure yet', score: {} }
      ]
    },
    {
      q: 'What would help most?',
      options: [
        { label: 'A plan to reach the right people', score: { brand: 2 } },
        { label: 'A site that works on desktop and mobile', score: { web: 2 } },
        { label: 'One consistent voice across every channel', score: { systems: 2 } },
        { label: 'Media targeting, rates, and measurement', score: { brand: 1 } }
      ]
    },
    {
      q: 'Which of these are you working with?',
      options: [
        { label: 'Broadcast, radio, or social media', score: { brand: 1 } },
        { label: 'WordPress or Elementor', score: { web: 1 } },
        { label: 'Email and SMS tools like Mailchimp or Clearstream', score: { systems: 1 } },
        { label: 'None of these yet', score: {} }
      ]
    }
  ];

  var steps = root.querySelector('.quiz-steps');
  var bar = root.querySelector('.quiz-progress span');
  var scores, index;

  function reset() {
    scores = { brand: 0, web: 0, systems: 0 };
    index = 0;
    render();
  }

  function render() {
    bar.style.width = (index / QUESTIONS.length * 100) + '%';
    steps.innerHTML = '';
    if (index >= QUESTIONS.length) return result();
    var item = QUESTIONS[index];
    var fs = document.createElement('fieldset');
    fs.className = 'quiz-step active';
    var legend = document.createElement('legend');
    legend.textContent = item.q;
    fs.appendChild(legend);
    var small = document.createElement('p');
    small.className = 'small';
    small.style.marginBottom = '16px';
    small.textContent = 'Question ' + (index + 1) + ' of ' + QUESTIONS.length;
    fs.appendChild(small);
    var list = document.createElement('div');
    list.className = 'options';
    var tints = ['lavender', 'sky', 'mint', 'peach'];
    item.options.forEach(function (opt, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'option';
      b.innerHTML = '<span class="dot tint-' + tints[i % 4] + '"></span>';
      b.appendChild(document.createTextNode(opt.label));
      b.addEventListener('click', function () {
        Object.keys(opt.score).forEach(function (k) { scores[k] += opt.score[k]; });
        index++;
        render();
        var first = steps.querySelector('button');
        if (first) first.focus({ preventScroll: true });
      });
      list.appendChild(b);
    });
    fs.appendChild(list);
    steps.appendChild(fs);
  }

  function result() {
    var best = 'brand';
    Object.keys(scores).forEach(function (k) { if (scores[k] > scores[best]) best = k; });
    var s = SERVICES[best];
    var wrap = document.createElement('div');
    wrap.className = 'quiz-step active quiz-result';
    wrap.innerHTML =
      '<span class="tag tint-' + s.tint + '">Your best fit</span>' +
      '<h3 tabindex="-1"></h3>' +
      '<p class="desc"></p>' +
      '<div class="quiz-actions">' +
        '<a class="btn" href="/contact?topic=' + encodeURIComponent(s.title) + '">Get in touch <span class="arrow" aria-hidden="true">&rarr;</span></a>' +
        '<a class="btn btn-ghost" href="#' + best + '">Read about it</a>' +
      '</div>' +
      '<p style="margin-top:18px"><button type="button" class="link-btn">Start over</button></p>';
    wrap.querySelector('h3').textContent = s.title;
    wrap.querySelector('.desc').textContent = s.desc;
    wrap.querySelector('.link-btn').addEventListener('click', reset);
    steps.appendChild(wrap);
    wrap.querySelector('h3').focus({ preventScroll: true });
  }

  reset();
})();
