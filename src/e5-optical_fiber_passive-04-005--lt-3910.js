/* eslint-disable */
// Auto-exported from items_workspaces/LT-3910.json -> implementation.js_code
// Calculator LT-3910 | slug e5-optical_fiber_passive-04-005--lt-3910 | https://www.supercalculator.top/calc/e5-optical_fiber_passive-04-005--lt-3910
// Standard ref: EXT5-IEC60794
// Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

function calculate(inputs, units) {
  const inp = inputs || {};
  const u = units || {};

  const num = function (v, d) {
    if (typeof v === 'number') {
      return isFinite(v) ? v : d;
    }
    const n = parseFloat(v);
    return isFinite(n) ? n : d;
  };

  const str = function (v, d) {
    return (typeof v === 'string' && v.length > 0) ? v : d;
  };

  const round = function (v, n) {
    if (!isFinite(v)) return 0;
    const p = Math.pow(10, n);
    return Math.round(v * p) / p;
  };

  const FACTORS = {
    cable_od: { mm: 0.001, cm: 0.01, m: 1, in: 0.0254 },
    gauge_length: { m: 1, mm: 0.001, cm: 0.01, in: 0.0254 },
    twist_angle: { deg: Math.PI / 180, rad: 1 },
    fiber_excess_length: { '%': 1, '\u2030': 0.1 },
    fiber_radius_ratio: { ratio: 1 },
    twist_cycles: { cycle: 1 },
    test_temperature: { '\u00b0C': 1 }
  };

  const DEFAULTS = {
    cable_od: 'mm',
    gauge_length: 'm',
    twist_angle: 'deg',
    fiber_excess_length: '%',
    fiber_radius_ratio: 'ratio',
    twist_cycles: 'cycle',
    test_temperature: '\u00b0C'
  };

  const conv = function (key, value) {
    const table = FACTORS[key] || {};
    const unit = str(u[key], DEFAULTS[key]);
    let factor = 1;
    if (Object.prototype.hasOwnProperty.call(table, unit)) {
      factor = table[unit];
    } else if (Object.prototype.hasOwnProperty.call(table, DEFAULTS[key])) {
      factor = table[DEFAULTS[key]];
    }
    return value * factor;
  };

  const od_m = Math.max(conv('cable_od', Math.abs(num(inp.cable_od, 14))), 1e-6);
  const len_m = Math.max(conv('gauge_length', Math.abs(num(inp.gauge_length, 2))), 1e-6);
  const theta_rad = Math.max(conv('twist_angle', Math.abs(num(inp.twist_angle, 180))), 0);
  const theta_deg = theta_rad * 180 / Math.PI;
  const cycles = Math.max(Math.round(Math.abs(num(inp.twist_cycles, 10))), 0);
  const excess_pct = Math.min(Math.max(conv('fiber_excess_length', Math.abs(num(inp.fiber_excess_length, 0.4))), 0), 5);
  const ratio = Math.min(Math.max(num(inp.fiber_radius_ratio, 0.42), 0.01), 0.5);
  const mode = str(inp.twist_mode, 'bidirectional');
  const temp_c = num(inp.test_temperature, 20);

  const radius_m = ratio * od_m / 2;
  const tau = theta_rad / len_m;
  const gamma = radius_m * tau;
  const core_pct = gamma * 100;
  const fiber_pct = Math.max(0, core_pct - excess_pct);
  const gradient = theta_deg / len_m;
  const cyc_factor = (mode === 'unidirectional') ? 1 : 2;
  const cumulative = cyc_factor * theta_deg * cycles;
  const margin = (0.6 - fiber_pct) / 0.6 * 100;

  let status = 'safe';
  let idx = 0;
  if (fiber_pct >= 0.6) {
    status = 'critical';
    idx = 2;
  } else if (fiber_pct >= 0.2) {
    status = 'warning';
    idx = 1;
  }

  const steps = [
    {
      step_no: 1,
      key: 'unit_normalization',
      formula: 'OD[m], L[m], theta[rad] = normalize(input, unit)',
      substituted: 'OD = ' + od_m.toFixed(6) + ' m; L = ' + len_m.toFixed(6) + ' m; theta = ' + theta_rad.toFixed(6) + ' rad; T = ' + temp_c.toFixed(1) + ' C',
      value: round(theta_deg, 4),
      unit: 'deg'
    },
    {
      step_no: 2,
      key: 'strand_radius',
      formula: 'r_s = k * OD / 2',
      substituted: 'r_s = ' + ratio.toFixed(3) + ' * ' + od_m.toFixed(6) + ' / 2 = ' + radius_m.toFixed(8) + ' m',
      value: round(radius_m * 1000, 4),
      unit: 'mm'
    },
    {
      step_no: 3,
      key: 'twist_gradient',
      formula: 'tau = theta / L',
      substituted: 'tau = ' + theta_rad.toFixed(6) + ' / ' + len_m.toFixed(6) + ' = ' + tau.toFixed(6) + ' rad/m',
      value: round(tau, 6),
      unit: 'rad/m'
    },
    {
      step_no: 4,
      key: 'core_shear_strain',
      formula: 'epsilon_core = r_s * tau',
      substituted: 'epsilon_core = ' + radius_m.toFixed(8) + ' * ' + tau.toFixed(6) + ' = ' + gamma.toFixed(8),
      value: round(core_pct, 6),
      unit: '%'
    },
    {
      step_no: 5,
      key: 'fiber_net_strain',
      formula: 'epsilon_f = max(0, epsilon_core - epsilon_slack)',
      substituted: 'epsilon_f = max(0, ' + core_pct.toFixed(6) + ' - ' + excess_pct.toFixed(4) + ') = ' + fiber_pct.toFixed(6) + ' %',
      value: round(fiber_pct, 6),
      unit: '%'
    },
    {
      step_no: 6,
      key: 'cumulative_and_margin',
      formula: 'Sum_theta = c * theta * N ; M = (0.6 - epsilon_f) / 0.6 * 100',
      substituted: 'Sum_theta = ' + cyc_factor + ' * ' + theta_deg.toFixed(4) + ' * ' + cycles + ' = ' + cumulative.toFixed(3) + ' deg; M = ' + margin.toFixed(3) + ' %',
      value: round(cumulative, 3),
      unit: 'deg'
    }
  ];

  return {
    outputs: {
      fiber_strain_pct: round(fiber_pct, 6),
      core_shear_strain_pct: round(core_pct, 6),
      twist_gradient_deg_per_m: round(gradient, 4),
      cumulative_twist_angle_deg: round(cumulative, 3),
      fiber_slack_pct: round(excess_pct, 4),
      safety_margin_pct: round(margin, 3)
    },
    steps: steps,
    status: status,
    triggered_threshold_index: idx
  };
}


module.exports = { calculate };
