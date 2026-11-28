(function () {
  var root = document.querySelector('[data-quiz]');
  if (!root) return;

  var SERVICES = {
    leadership: { title: 'Marketing leadership', tint: 'lavender' },
    comms: { title: 'Communications', tint: 'mint' },
    web: { title: 'Web development', tint: 'sky' },
    consulting: { title: 'Consulting', tint: 'peach' }
  };

  var QUESTIONS = [
    {
      q: 'What brings you here?',
      options: [
        { label: 'I’m hiring a marketing or communications leader', score: { leadership: 2, comms: 1 } },
        { label: 'I need a website built or rebuilt', score: { web: 2 } },
        { label: 'I need help telling our story', score: { comms: 2 } },
        { label: 'I want an outside view on our strategy', score: { consulting: 2 } }
      ]
    },
    {
      q: 'What would success look like?',
      options: [
        { label: 'Someone to own marketing and lead the team', score: { leadership: 2 } },
        { label: 'A site that’s live, fast and easy to update', score: { web: 2 } },
        { label: 'Clear messaging people remember', score: { comms: 2 } },
        { label: 'A clear plan we can act on', score: { consulting: 2 } }
      ]
    },
    {
      q: 'How would you like to work together?',
      options: [
        { label: 'A full-time role', score: { leadership: 2, comms: 1 } },
        { label: 'A defined project', score: { web: 1, comms: 1 } },
        { label: 'Ongoing advice or a retainer', score: { consulting: 2 } },
        { label: 'Not sure yet', score: {} }
      ]
    }
  ];

  var steps = root.querySelector('.quiz-steps');
  var bar = root.querySelector('.quiz-progress span');
  var scores, index;

  function reset() {
    scores = { leadership: 0, comms: 0, web: 0, consulting: 0 };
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
    var best = 'leadership';
    Object.keys(scores).forEach(function (k) { if (scores[k] > scores[best]) best = k; });
    var s = SERVICES[best];
    var wrap = document.createElement('div');
    wrap.className = 'quiz-step active quiz-result';
    wrap.innerHTML =
      '<span class="tag tint-' + s.tint + '">Your best fit</span>' +
      '<h3 tabindex="-1">' + s.title + '</h3>' +
      '<p><span class="needs">[NEEDS: short description of ' + s.title.toLowerCase() + ']</span></p>' +
      '<div class="quiz-actions">' +
        '<a class="btn" href="/contact?topic=' + encodeURIComponent(s.title) + '">Get in touch <span class="arrow" aria-hidden="true">&rarr;</span></a>' +
        '<a class="btn btn-ghost" href="#' + best + '">Read about it</a>' +
      '</div>' +
      '<p style="margin-top:18px"><button type="button" class="link-btn">Start over</button></p>';
    wrap.querySelector('.link-btn').addEventListener('click', reset);
    steps.appendChild(wrap);
    wrap.querySelector('h3').focus({ preventScroll: true });
  }

  reset();
})();
