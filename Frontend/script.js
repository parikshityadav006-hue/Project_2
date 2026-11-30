const API_URL = 'http://127.0.0.1:5000/api/calculate';
const ML_API_URL = 'http://127.0.0.1:5000/api/predict';
let lastQuickChartResult = null;


// NAVIGATION — existing functionality preserved
const burger = document.querySelector('.burger');
const menu = document.getElementById('menu');

burger.addEventListener('click', () => {
  const open = menu.classList.toggle('open');
  burger.setAttribute('aria-expanded', open);
});

menu.addEventListener('click', e => {
  if (e.target.tagName === 'A') {
    menu.classList.remove('open');
    burger.setAttribute('aria-expanded', false);
  }
});

const links = [...menu.querySelectorAll('a')];

const io = new IntersectionObserver(entries => {
  entries.forEach(en => {
    if (en.isIntersecting) {
      links.forEach(a =>
        a.classList.toggle(
          'active',
          a.getAttribute('href') === '#' + en.target.id
        )
      );
    }
  });
}, { rootMargin: '-45% 0px -50% 0px' });

['about', 'how', 'calculator', 'insights'].forEach(id => {
  const section = document.getElementById(id);
  if (section) io.observe(section);
});

// COMMON HELPERS
function getNumber(id) {
  const value = Number(document.getElementById(id).value);

  if (!Number.isFinite(value) || value < 0) {
    throw new Error('Please enter valid non-negative numbers.');
  }

  return value;
}

async function calculateEmissions(data) {
  const response = await fetch(API_URL, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(data)
  });

  const result = await response.json();

  if (!response.ok) {
    throw new Error(result.error || 'Calculation failed.');
  }

  return result.data;
}

function showError(element, message) {
  element.innerHTML = `<p class="note">${message}</p>`;
}

function formatKg(value) {
  return `${Number(value).toFixed(2)} kg`;
}


// DISPLAY EMISSION BREAKDOWN
function renderEmissionCards(result, includeFood = false) {
  const categories = [
    {
      name: 'Electricity',
      value: result.electricity_kg_co2,
      unit: 'kg CO2',
      label: 'Electricity emissions'
    },
    {
      name: 'Transport',
      value: result.transport_kg_co2e,
      unit: 'kg CO2e',
      label: 'Transport emissions'
    }
  ];

  if (includeFood) {
    categories.push({
      name: 'Food',
      value: result.food_kg_co2e,
      unit: 'kg CO2e',
      label: 'Food emissions'
    });
  }

  const cards = categories.map(item => `
    <div class="emission-card">
      <span>${item.name}</span>
      <strong>${Number(item.value).toFixed(2)}</strong>
      <span>${item.unit} / year</span>
    </div>
  `).join('');

  return `
    <h3>Annual emission breakdown</h3>
    <div class="emission-cards">${cards}</div>

    <div class="final-indicator">
      <span>Combined activity indicator</span>
      <strong>${Number(result.combined_indicator_kg).toLocaleString('en-IN', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
      })} kg</strong>
      <p>Annual estimated indicator</p>
    </div>

    <p class="note">${result.unit_warning}</p>
  `;
    }

function updateEmissionChart(result, type = 'quick') {
  const isQuick = type === 'quick';

  const canvas = document.getElementById(
    isQuick ? 'quick-chart' : 'detailed-chart'
  );

  const message = document.getElementById(
    isQuick ? 'quick-chart-message' : 'detailed-chart-message'
  );

  if (!canvas || !message) {
    console.error('Chart canvas or message element not found.');
    return;
  }

  const items = [
    {
      label: 'Electricity',
      value: Number(result.electricity_kg_co2),
      color: '#176E6A'
    },
    {
      label: 'Transport',
      value: Number(result.transport_kg_co2e),
      color: '#4FA9A4'
    }
  ];

  if (!isQuick) {
    items.push({
      label: 'Food',
      value: Number(result.food_kg_co2e),
      color: '#C78B45'
    });
  }

  const total = items.reduce((sum, item) => sum + item.value, 0);

  if (!Number.isFinite(total) || total <= 0) {
    message.textContent = 'No emissions available for this estimate.';
    return;
  }

  const width = canvas.getBoundingClientRect().width;

  // Popup must be visible before drawing
  if (width <= 0) return;

  const height = 360;
  const scale = window.devicePixelRatio || 1;

  canvas.width = width * scale;
  canvas.height = height * scale;
  canvas.style.height = `${height}px`;

  const ctx = canvas.getContext('2d');
  ctx.scale(scale, scale);
  ctx.clearRect(0, 0, width, height);

  const centerX = width / 2;
  const centerY = 130;
  const radius = 75;

  let startAngle = -Math.PI / 2;

  items.forEach(item => {
    const percentage = item.value / total;
    const endAngle = startAngle + percentage * Math.PI * 2;

    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, startAngle, endAngle);
    ctx.strokeStyle = item.color;
    ctx.lineWidth = 28;
    ctx.stroke();

    startAngle = endAngle;
  });

  // Donut centre
  ctx.textAlign = 'center';
  ctx.fillStyle = '#73dad5ff';
  ctx.font = 'bold 22px Arial';
  ctx.fillText('100%', centerX, centerY + 7);

  // Percentage legend
  items.forEach((item, index) => {
    const y = 245 + index * 32;
    const percentage = (item.value / total) * 100;

    ctx.fillStyle = item.color;
    ctx.fillRect(20, y - 12, 14, 14);

    ctx.textAlign = 'left';
    ctx.fillStyle = '#243D32';
    ctx.font = '14px Arial';
    ctx.fillText(item.label, 44, y);

    ctx.textAlign = 'right';
    ctx.fillText(
      `${percentage.toFixed(1)}%  ·  ${item.value.toFixed(2)} kg`,
      width - 20,
      y
    );
  });

  message.textContent =
    `Total: ${total.toFixed(2)} kg CO₂e/year · Categories add up to 100%.`;
}
// AI CATEGORY BREAKDOWN (estimated from user inputs)
function buildAIBreakdown(data, totalEmission) {
  const num = key => Math.max(0, Number(data[key]) || 0);
  const txt = key => String(data[key] || '').toLowerCase();

  let home = 1;
  const heating = txt('Heating Energy Source');
  const efficiency = txt('Energy efficiency');

  if (/coal|oil|gas|wood/.test(heating)) home += 1.5;
  else if (/electric/.test(heating)) home += 1;
  else if (/solar|renewable/.test(heating)) home += 0.4;

  if (/good|high|efficient/.test(efficiency)) home *= 0.8;
  if (/poor|low|inefficient/.test(efficiency)) home *= 1.2;

  let transport = 1 + num('Vehicle Monthly Distance Km') / 500;

  if (/public|bus|train|metro/.test(txt('Transport'))) {
    transport *= 0.8;
  }

  if (/electric|hybrid/.test(txt('Vehicle Type'))) {
    transport *= 0.8;
  }

  let food = 1 + num('Monthly Grocery Bill') / 3000;

  if (/meat|non.?veg|omnivore/.test(txt('Diet'))) food += 1.5;
  else if (/vegetarian|vegan|plant/.test(txt('Diet'))) food += 0.7;

  const lifestyle = 1
    + num('How Many New Clothes Monthly') * 0.15
    + num('Waste Bag Weekly Count') * 0.1
    + num('How Long TV PC Daily Hour') * 0.05
    + num('How Long Internet Daily Hour') * 0.03;

  const categories = [
    { name: 'Home & Energy', score: home },
    { name: 'Transport', score: transport },
    { name: 'Food', score: food },
    { name: 'Lifestyle & Waste', score: lifestyle }
  ];

  const scoreTotal = categories.reduce(
    (sum, item) => sum + item.score, 0
  );

  categories.forEach(item => {
    item.percentage = scoreTotal
      ? item.score / scoreTotal * 100
      : 0;

    item.value = totalEmission * item.percentage / 100;
  });

  return categories;
}


function renderAIBreakdownCards(totalEmission, categories) {
  const cards = categories.map(item => `
    <div class="emission-card">
      <span>${item.name}</span>
      <strong>${item.value.toFixed(2)}</strong>
      <span>${item.percentage.toFixed(1)}% · kg CO₂e/year</span>
    </div>
  `).join('');

  return `
    <h3>Your AI Carbon Prediction</h3>

    <p class="result-value">
      ${totalEmission.toFixed(2)} kg CO₂e
    </p>

    <h3>Estimated category breakdown</h3>

    <div class="emission-cards">
      ${cards}
    </div>

    <div class="final-indicator">
      <span>AI predicted total emission</span>
      <strong>
        ${totalEmission.toLocaleString('en-IN', {
          minimumFractionDigits: 2,
          maximumFractionDigits: 2
        })} kg
      </strong>
      <p>Annual lifestyle-based estimate</p>
    </div>

    <p class="note">
      The model predicts the total. Category percentages are estimated
      from your lifestyle inputs, not separate model predictions.
    </p>
  `;
}

// QUICK ESTIMATE
document.getElementById('calc-form').addEventListener('submit', async e => {
  e.preventDefault();

  const resultBox = document.getElementById('result');
  resultBox.textContent = 'Calculating...';

  try {
    const dailyKm = getNumber('km');
    const monthlyKwh = getNumber('kwh');
    const mode = document.getElementById('mode').selectedOptions[0].text;

    const householdMembers = getNumber('quick-household-members');

    if (!Number.isInteger(householdMembers) || householdMembers < 1) {
      throw new Error('Household members must be a whole number of at least 1.');
    }

    const transport = {
      'Car': 'car_km',
      'Two-wheeler': 'scooter_km',
      'Bus': 'bus_km',
      'Metro or train': 'metro_km'
    };

    const data = {
      monthly_kwh: monthlyKwh,
      household_members: householdMembers,
      car_km: 0,
      scooter_km: 0,
      bus_km: 0,
      metro_km: 0,
      rice_kg: 0,
      mutton_kg: 0,
      milk_kg: 0
    };

    if (transport[mode]) {
      data[transport[mode]] = dailyKm * 30;
    }

    const result = await calculateEmissions(data);

    resultBox.innerHTML = `
      ${renderEmissionCards(result)}
      <p class="note">Quick estimate includes electricity and transport only. Food is not included.</p>
    `;
    lastQuickChartResult = result;
  updateEmissionChart(result, 'quick');
  } catch (error) {
    showError(resultBox, error.message);
  }
});

// Charts modal
const chartsModal = document.getElementById('charts-modal');
const openChartsBtn = document.getElementById('open-charts');
const closeChartsBtn = document.getElementById('close-charts');

openChartsBtn.addEventListener('click', (event) => {
  event.preventDefault();

  chartsModal.classList.add('active');
  chartsModal.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';

  requestAnimationFrame(() => {
    requestAnimationFrame(() => {
      if (lastQuickChartResult) {
        updateEmissionChart(lastQuickChartResult, 'quick');
      }

      if (lastAIChartEmission !== null) {
  updateAIChart(lastAIChartEmission);
}
    });
  });
});

closeChartsBtn.addEventListener('click', () => {
  chartsModal.classList.remove('active');
  chartsModal.setAttribute('aria-hidden', 'true');
  document.body.style.overflow = '';
});

// Close when clicking outside the popup
chartsModal.addEventListener('click', (event) => {
  if (event.target === chartsModal) {
    chartsModal.classList.remove('active');
    chartsModal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }
});

// Close with Escape key
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') {
    chartsModal.classList.remove('active');
    chartsModal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }
});

/* =================================
   MACHINE LEARNING CARBON PREDICTION
================================= */

const mlForm = document.getElementById('ml-form');
const mlResult = document.getElementById('ml-result');

if (mlForm && mlResult) {
  mlForm.addEventListener('submit', async function (event) {
    event.preventDefault();

    const formData = new FormData(mlForm);

    // Convert selected options into Python-list style strings
    function selectedListString(id) {
      const select = document.getElementById(id);
      const values = Array.from(select.selectedOptions)
        .map(option => option.value);

      return '[' + values.map(value => "'" + value + "'").join(', ') + ']';
    }

    const data = {};

    // Collect all form fields
    for (const [key, value] of formData.entries()) {
      data[key] = value;
    }

    // Convert numeric fields into numbers
    const numericFields = [
      'Monthly Grocery Bill',
      'Vehicle Monthly Distance Km',
      'Waste Bag Weekly Count',
      'How Long TV PC Daily Hour',
      'How Many New Clothes Monthly',
      'How Long Internet Daily Hour'
    ];

    for (const field of numericFields) {
      const numberValue = Number(data[field]);

      if (!Number.isFinite(numberValue) || numberValue < 0) {
        mlResult.innerHTML =
          '<p class="note">Please enter valid non-negative numbers.</p>';
        return;
      }

      data[field] = numberValue;
    }

    // Multi-select values must match the dataset format
    data['Recycling'] = selectedListString('ml-recycling');
    data['Cooking_With'] = selectedListString('ml-cooking');

    mlResult.innerHTML = '<p class="note">Predicting your carbon emission...</p>';

    try {
      const response = await fetch(ML_API_URL, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
      });

      const result = await response.json();

      if (!response.ok) {
        throw new Error(result.error || 'Prediction failed.');
      }

     const emission = Number(result.predicted_carbon_emission);

const categories = buildAIBreakdown(data, emission);

mlResult.innerHTML = renderAIBreakdownCards(
  emission,
  categories
);

      mlResult.innerHTML = `
  <h3>Your AI Carbon Prediction</h3>

 

  <h3>Annual emission breakdown</h3>

  <div class="emission-grid">
    ${categories.map(item => `
      <div class="emission-card">
        <p>${item.name}</p>
        <h2>${item.value.toFixed(2)}</h2>
        <p>kg CO₂e / year</p>
        <p>${item.percentage.toFixed(1)}%</p>
      </div>
    `).join('')}
  </div>

  <div class="combined-indicator">
    <p>AI predicted total emission</p>
    <h1>${emission.toFixed(2)} kg</h1>
    <p>Annual estimated indicator</p>
  </div>

  <p class="result-note">
    Category values are estimated allocations of the AI total
    based on your lifestyle inputs.
  </p>
`;
    } catch (error) {
      mlResult.innerHTML =
        `<p class="note">${error.message || 'Could not connect to prediction server.'}</p>`;
    }
  });
}

