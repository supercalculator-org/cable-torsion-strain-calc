# Auto-exported from items_workspaces/LT-3910.json -> implementation.python_code
# Calculator LT-3910 | slug e5-optical_fiber_passive-04-005--lt-3910 | https://www.supercalculator.top/calc/e5-optical_fiber_passive-04-005--lt-3910
# Standard ref: EXT5-IEC60794
# Pure function, zero external dependencies. Returns { outputs, steps, status, triggered_threshold_index }.

import math


def calculate(inputs: dict, units: dict) -> dict:
    inp = inputs if isinstance(inputs, dict) else {}
    u = units if isinstance(units, dict) else {}

    def num(v, d):
        if isinstance(v, bool):
            return d
        if isinstance(v, (int, float)):
            f = float(v)
            return f if math.isfinite(f) else d
        try:
            f = float(v)
            return f if math.isfinite(f) else d
        except (TypeError, ValueError):
            return d

    def sstr(v, d):
        return v if isinstance(v, str) and len(v) > 0 else d

    factors = {
        'cable_od': {'mm': 0.001, 'cm': 0.01, 'm': 1.0, 'in': 0.0254},
        'gauge_length': {'m': 1.0, 'mm': 0.001, 'cm': 0.01, 'in': 0.0254},
        'twist_angle': {'deg': math.pi / 180.0, 'rad': 1.0},
        'fiber_excess_length': {'%': 1.0, '\u2030': 0.1},
        'fiber_radius_ratio': {'ratio': 1.0},
        'twist_cycles': {'cycle': 1.0},
        'test_temperature': {'\u00b0C': 1.0}
    }

    defaults = {
        'cable_od': 'mm',
        'gauge_length': 'm',
        'twist_angle': 'deg',
        'fiber_excess_length': '%',
        'fiber_radius_ratio': 'ratio',
        'twist_cycles': 'cycle',
        'test_temperature': '\u00b0C'
    }

    def conv(key, value):
        table = factors.get(key, {})
        unit = sstr(u.get(key), defaults[key])
        if unit in table:
            factor = table[unit]
        elif defaults[key] in table:
            factor = table[defaults[key]]
        else:
            factor = 1.0
        return value * factor

    od_m = max(conv('cable_od', abs(num(inp.get('cable_od'), 14.0))), 1e-6)
    len_m = max(conv('gauge_length', abs(num(inp.get('gauge_length'), 2.0))), 1e-6)
    theta_rad = max(conv('twist_angle', abs(num(inp.get('twist_angle'), 180.0))), 0.0)
    theta_deg = theta_rad * 180.0 / math.pi
    cycles = max(int(round(abs(num(inp.get('twist_cycles'), 10.0)))), 0)
    excess_pct = min(max(conv('fiber_excess_length', abs(num(inp.get('fiber_excess_length'), 0.4))), 0.0), 5.0)
    ratio = min(max(num(inp.get('fiber_radius_ratio'), 0.42), 0.01), 0.5)
    mode = sstr(inp.get('twist_mode'), 'bidirectional')
    temp_c = num(inp.get('test_temperature'), 20.0)

    radius_m = ratio * od_m / 2.0
    tau = theta_rad / len_m
    gamma = radius_m * tau
    core_pct = gamma * 100.0
    fiber_pct = max(0.0, core_pct - excess_pct)
    gradient = theta_deg / len_m
    cyc_factor = 1 if mode == 'unidirectional' else 2
    cumulative = cyc_factor * theta_deg * cycles
    margin = (0.6 - fiber_pct) / 0.6 * 100.0

    status = 'safe'
    idx = 0
    if fiber_pct >= 0.6:
        status = 'critical'
        idx = 2
    elif fiber_pct >= 0.2:
        status = 'warning'
        idx = 1

    def rnd(v, n):
        if not math.isfinite(v):
            return 0.0
        return round(v, n)

    steps = [
        {
            'step_no': 1,
            'key': 'unit_normalization',
            'formula': 'OD[m], L[m], theta[rad] = normalize(input, unit)',
            'substituted': 'OD = ' + format(od_m, '.6f') + ' m; L = ' + format(len_m, '.6f') + ' m; theta = ' + format(theta_rad, '.6f') + ' rad; T = ' + format(temp_c, '.1f') + ' C',
            'value': rnd(theta_deg, 4),
            'unit': 'deg'
        },
        {
            'step_no': 2,
            'key': 'strand_radius',
            'formula': 'r_s = k * OD / 2',
            'substituted': 'r_s = ' + format(ratio, '.3f') + ' * ' + format(od_m, '.6f') + ' / 2 = ' + format(radius_m, '.8f') + ' m',
            'value': rnd(radius_m * 1000.0, 4),
            'unit': 'mm'
        },
        {
            'step_no': 3,
            'key': 'twist_gradient',
            'formula': 'tau = theta / L',
            'substituted': 'tau = ' + format(theta_rad, '.6f') + ' / ' + format(len_m, '.6f') + ' = ' + format(tau, '.6f') + ' rad/m',
            'value': rnd(tau, 6),
            'unit': 'rad/m'
        },
        {
            'step_no': 4,
            'key': 'core_shear_strain',
            'formula': 'epsilon_core = r_s * tau',
            'substituted': 'epsilon_core = ' + format(radius_m, '.8f') + ' * ' + format(tau, '.6f') + ' = ' + format(gamma, '.8f'),
            'value': rnd(core_pct, 6),
            'unit': '%'
        },
        {
            'step_no': 5,
            'key': 'fiber_net_strain',
            'formula': 'epsilon_f = max(0, epsilon_core - epsilon_slack)',
            'substituted': 'epsilon_f = max(0, ' + format(core_pct, '.6f') + ' - ' + format(excess_pct, '.4f') + ') = ' + format(fiber_pct, '.6f') + ' %',
            'value': rnd(fiber_pct, 6),
            'unit': '%'
        },
        {
            'step_no': 6,
            'key': 'cumulative_and_margin',
            'formula': 'Sum_theta = c * theta * N ; M = (0.6 - epsilon_f) / 0.6 * 100',
            'substituted': 'Sum_theta = ' + str(cyc_factor) + ' * ' + format(theta_deg, '.4f') + ' * ' + str(cycles) + ' = ' + format(cumulative, '.3f') + ' deg; M = ' + format(margin, '.3f') + ' %',
            'value': rnd(cumulative, 3),
            'unit': 'deg'
        }
    ]

    return {
        'outputs': {
            'fiber_strain_pct': rnd(fiber_pct, 6),
            'core_shear_strain_pct': rnd(core_pct, 6),
            'twist_gradient_deg_per_m': rnd(gradient, 4),
            'cumulative_twist_angle_deg': rnd(cumulative, 3),
            'fiber_slack_pct': rnd(excess_pct, 4),
            'safety_margin_pct': rnd(margin, 3)
        },
        'steps': steps,
        'status': status,
        'triggered_threshold_index': idx
    }


if __name__ == '__main__':
    import json
    print(json.dumps(calculate({'cable_od': 14, 'gauge_length': 2, 'twist_angle': 180, 'twist_cycles': 10, 'fiber_excess_length': 0.4, 'fiber_radius_ratio': 0.42, 'twist_mode': 'bidirectional', 'test_temperature': 20}, {'cable_od': 'mm', 'gauge_length': 'm', 'twist_angle': 'deg', 'twist_cycles': 'cycle', 'fiber_excess_length': '%', 'fiber_radius_ratio': 'ratio', 'test_temperature': '°C'}), ensure_ascii=False, indent=2))
