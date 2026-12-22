
# GridSense

Intelligent Solar Energy Management and Predictive Load Scheduling

## Project Overview

GridSense is an independent electrical engineering project
investigating how predictive load scheduling can improve
the utilization of solar energy and battery storage.

## Objectives

- Develop a mathematical energy system simulation.
- Build an ESP32-based electrical monitoring prototype.
- Collect and analyze electrical measurements.
- Develop and evaluate energy management algorithms.
- Create an interactive monitoring dashboard.

## Technologies

- Python
- C++
- ESP32
- Electrical Engineering
- Mathematical Optimization
- Git

## Project Status

**Phase 1 – Energy System Simulation and Analysis**

### Completed

- Mathematical solar generation model
- Electrical load model
- Battery storage model
- Single-day energy simulation
- Battery capacity parameter study
- Seven-day energy simulation
- Weather-dependent solar generation
- Modular software architecture
- Automated unit and integration testing
- Energy conservation verification

### In Progress

- Battery capacity analysis under variable weather conditions
- Energy system performance optimization

### Planned

- ESP32-based monitoring prototype
- Electrical power measurements
- Experimental model validation
- Predictive load scheduling
- Interactive monitoring dashboard

## Development Log

### December 2026

- Initialized the project and configured the development environment.
- Developed mathematical solar, load and battery models.
- Implemented a 24-hour energy system simulation.
- Conducted a battery capacity parameter study.
- Extended the simulation to seven consecutive days.
- Introduced variable weather conditions.
- Refactored the simulation into reusable functions.
- Implemented 52 automated tests.
- Verified energy conservation across both simulation scenarios.

## Installation and Usage

### Requirements

- Python 3
- pip
- Matplotlib
- Git

### Installation

Clone the repository:

```bash
git clone https://github.com/robinsch06/GridSense.git
cd GridSense
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### Running the Simulations

Single-day simulation:

```bash
python simulation.py
```

Battery capacity study:

```bash
python capacity_study.py
```

Seven-day simulation with and without weather effects:

```bash
python multi_day_simulation.py
```

### Running the Tests

```bash
python -m unittest discover -v
```

## Initial Simulation Results

The initial simulation models a solar-powered energy system
over 24 hours with a time resolution of five minutes.

### System Parameters

- Peak solar power: 120 W
- Battery capacity: 300 Wh
- Initial state of charge: 50%
- Charging and discharging efficiency: 95%

### Battery State of Charge

![Battery SOC Simulation](battery_soc.png)

The simulated results indicate periods of insufficient
energy supply during the night and unused solar energy
when the battery reaches its maximum capacity.

These results are based on a simplified mathematical
model and have not yet been validated using real hardware.


## Battery Capacity Study

A parameter study was conducted across 31 battery
capacities ranging from 350 Wh to 500 Wh, using
increments of 5 Wh.

All simulations used an identical initial stored
energy of 150 Wh.

![Battery Capacity Study](capacity_study.png)

### Key Finding

Under the simulated conditions, energy demand
coverage reaches a maximum of approximately
93.13% at a tested battery capacity of 375 Wh.

Increasing battery capacity beyond this point
does not improve demand coverage for the
simulated day.

Multi-day simulations and variable weather
conditions are required before determining
an optimal battery size.

## Seven-Day Simulation

The simulation was extended from a single day to seven consecutive days. The battery state is carried forward continuously without resetting at midnight.

### Simulation Parameters

- Simulation duration: 168 hours
- Time step: 5 minutes
- Simulation steps: 2016
- Battery capacity: 300 Wh
- Initial battery energy: 150 Wh
- Identical solar generation and load profiles for each day

### Results

| Metric | Result |
|---|---:|
| Solar energy generated | 6416.87 Wh |
| Total energy demand | 6510.00 Wh |
| Supplied energy | 4730.79 Wh |
| Unmet energy demand | 1779.21 Wh |
| Unused solar energy | 1613.06 Wh |
| Battery losses | 223.03 Wh |
| Final battery energy | 0.00 Wh |
| Demand coverage | 72.67% |
| Energy balance check | PASSED |

![Seven-Day Battery Simulation](multi_day_simulation.png)

### Key Findings

The battery repeatedly reaches its maximum capacity during the day and becomes fully depleted during the night.

Approximately 25.14% of the generated solar energy remains unused, while 27.33% of the total energy demand cannot be supplied.

These results highlight the importance of battery sizing and intelligent load scheduling.

### Limitations

The baseline simulation assumes identical daily solar generation
and consumption profiles. It serves as a reference scenario for
evaluating the impact of variable weather conditions.

## Weather Model

A simplified weather model was introduced to investigate
the influence of varying solar generation on battery
performance and energy demand coverage.

The model applies a dimensionless weather factor to the
original solar power profile.

### Mathematical Model

The weather-dependent solar power is calculated as:

$$
P_{actual}(t) = P_{solar}(t) \cdot f_{weather}(d)
$$

Where:

- P_actual(t): Adjusted solar power in watts
- P_solar(t): Original solar power in watts
- f_weather(d): Weather factor for the corresponding day

The weather factor ranges from 0 to 1.

### Weather Profile

| Day | Weather condition | Weather factor | Peak solar power |
|---|---|---:|---:|
| Monday | Sunny | 1.00 | 120 W |
| Tuesday | Partly cloudy | 0.80 | 96 W |
| Wednesday | Cloudy | 0.50 | 60 W |
| Thursday | Heavily overcast | 0.25 | 30 W |
| Friday | Overcast | 0.35 | 42 W |
| Saturday | Partly cloudy | 0.75 | 90 W |
| Sunday | Sunny | 1.00 | 120 W |

These weather conditions are synthetic scenarios and
do not represent measured meteorological data.

## Weather-Dependent Seven-Day Simulation

The seven-day simulation was extended to incorporate
variable daily weather conditions while maintaining
identical battery parameters and electrical load profiles.

Two scenarios were evaluated:

- Baseline simulation with constant daily solar profiles.
- Weather-dependent simulation with variable solar generation.

Both scenarios use the same simulation algorithm,
allowing a direct comparison of their results.

### Battery State of Charge

![Weather-Dependent Battery Simulation](weather_simulation.png)

### Simulation Results

| Metric | Baseline | Variable Weather |
|---|---:|---:|
| Solar energy generated | 6416.87 Wh | 4262.64 Wh |
| Total energy demand | 6510.00 Wh | 6510.00 Wh |
| Supplied energy | 4730.79 Wh | 3714.55 Wh |
| Unmet energy demand | 1779.21 Wh | 2795.45 Wh |
| Unused solar energy | 1613.06 Wh | 548.13 Wh |
| Battery losses | 223.03 Wh | 149.96 Wh |
| Final battery energy | 0.00 Wh | 0.00 Wh |
| Demand coverage | 72.67% | 57.06% |
| Energy balance check | PASSED | PASSED |

### Key Findings

Variable weather conditions reduced energy demand coverage
from 72.67% to 57.06%, corresponding to a decrease of
15.61 percentage points.

The reduction in solar generation resulted in longer
periods of battery depletion and increased unmet
energy demand.

Despite insufficient overall energy supply, 548.13 Wh
of solar energy remained unused due to battery capacity
and charging power constraints.

These findings highlight the importance of evaluating
battery sizing and energy management strategies under
variable operating conditions.

### Engineering Analysis – Critical Weather Factor

A critical weather factor was derived to determine the
minimum solar generation required to cover the base load
and enable battery charging.

The system has a maximum solar power of 120 W and
a constant base load of 30 W.

The critical weather factor is calculated as:

$$
f_{critical} = \frac{P_{base}}{P_{solar,max}}
$$

$$
f_{critical} = \frac{30}{120} = 0.25
$$

This results in three operating conditions:

| Weather factor | System behaviour |
|---|---|
| f < 0.25 | Solar generation never covers the base load |
| f = 0.25 | Solar generation covers the base load only at solar noon |
| f > 0.25 | Surplus power may be available for battery charging |

### Hypothesis and Verification

Based on this calculation, it was predicted that the
battery would not charge during the fourth simulation
day, when the weather factor equals 0.25.

The maximum available solar power on this day is:

$$
P_{solar,max} = 120 \cdot 0.25 = 30 \text{ W}
$$

Since the minimum electrical load is also 30 W,
no surplus power is available for battery charging.

The simulation confirmed this hypothesis. The battery
state of charge remained at 0% throughout the fourth day.

An automated integration test was implemented to verify
that the battery state of charge never increases during
this period.

### Model Limitations

- Weather factors remain constant throughout each day.
- Solar generation follows a simplified sinusoidal profile.
- Temperature effects and seasonal variations are neglected.
- Battery degradation and self-discharge are not modelled.
- Weather conditions are synthetic.
- Experimental hardware validation is still pending.

## Software Architecture

GridSense follows a modular software architecture.
Individual components are separated into dedicated
Python modules to improve maintainability, reusability
and testability.

| File | Responsibility |
|---|---|
| solar_model.py | Solar power generation and electrical load profiles |
| battery_model.py | Battery charging, discharging and energy storage |
| weather_model.py | Weather factors and input validation |
| simulation.py | Single-day energy simulation |
| capacity_study.py | Battery capacity parameter study |
| multi_day_simulation.py | Multi-day simulation and scenario comparison |

### Simulation Functions

The multi-day simulation was refactored into two
reusable functions.

- `run_simulation(use_weather=True)` performs the energy
  simulation and returns the results as a Python dictionary.
- `plot_simulation(results, title, filename)` generates
  and saves the battery state-of-charge graph.

The simulation can be executed with or without weather
effects, enabling reproducible scenario comparisons.

## Software Testing and Validation

GridSense includes an automated test suite based on
Python's built-in unittest framework.

### Test Coverage

| Component | Tests | Status |
|---|---:|---|
| Battery model | 10 | Passed |
| Solar generation model | 7 | Passed |
| Electrical load model | 6 | Passed |
| Input validation | 8 | Passed |
| Weather model | 10 | Passed |
| Integration tests | 11 | Passed |
| **Total** | **52** | **Passed** |

### Unit Testing

Unit tests verify individual model components, including:

- Battery charging and discharging behaviour
- Battery capacity constraints
- Charging and discharging efficiency
- Solar generation at different times of day
- Electrical load profiles
- Weather factor boundaries
- Invalid input handling

### Integration Testing

Integration tests verify the interaction between
multiple model components and the complete simulation.

The following properties are evaluated:

- Simulation duration and time resolution
- Energy conservation
- Total energy demand
- Weather-dependent solar generation
- Battery state-of-charge limits
- Critical weather factor behaviour
- Energy demand coverage

### Regression Testing

Selected numerical results are verified against
reference values to detect unintended changes
during future development.

### Energy Conservation

The simulation verifies the following energy balance:

$$
E_{solar} + E_{initial} =
E_{supplied} + E_{unused} + E_{losses} + E_{final}
$$

The absolute energy balance error must remain below
0.000001 Wh.

### Running the Tests

Execute the following command from the project directory:

    python -m unittest discover -v

### Validation Limitations

Automated tests verify selected mathematical and
software properties. Experimental validation against
physical hardware is still pending.