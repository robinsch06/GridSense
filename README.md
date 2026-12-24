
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
- Multi-day battery capacity analysis
- Automated parameter studies
- Battery capacity plateau identification
- Comparative scenario analysis
- CSV data export
- Configurable peak solar generation power
- Solar power parameter study
- Automated solar power requirement analysis
- Weather-dependent solar power comparison
- Solar panel sizing analysis
- Combined solar power and battery capacity optimisation
- Two-dimensional parameter analysis and heatmap visualisation
- Battery charging power sensitivity analysis
- Pareto optimisation for 95% energy demand coverage
- Fine parameter analysis with 1 W and 1 Wh resolution

### In Progress

- Energy system performance analysis
- Hardware selection and prototype planning

### Planned

- Battery charging power optimization
- ESP32-based monitoring prototype
- Electrical power measurements
- Sensor calibration and measurement accuracy analysis
- Experimental model validation
- Predictive load scheduling
- Interactive monitoring dashboard
- Initial battery energy sensitivity analysis

## Development Log

### December 2026

#### Initial Development

- Initialized the project and configured the development environment.
- Developed mathematical solar, load and battery models.
- Implemented a 24-hour energy system simulation.
- Conducted a battery capacity parameter study.
- Extended the simulation to seven consecutive days.

#### Weather Modelling and Software Architecture

- Introduced variable weather conditions.
- Derived the critical weather factor mathematically.
- Refactored the simulation into reusable functions.
- Implemented 52 automated tests.
- Verified energy conservation across both simulation scenarios.

#### Extended Battery Capacity Analysis

- Introduced configurable battery capacity and initial energy.
- Evaluated 37 battery capacities across two weather scenarios.
- Performed 74 simulations with 149184 simulation steps in total.
- Investigated demand coverage, unused energy and unmet demand.
- Identified a battery capacity plateau at 500 Wh in both scenarios.
- Evaluated the initial engineering hypothesis.
- Derived the theoretical upper limit of demand coverage.
- Implemented automated CSV data export.
- Extended the automated test suite to 57 tests.

#### Solar Power Parameter Study

- Introduced configurable peak solar generation power.
- Conducted a solar power parameter study with 82 seven-day simulations.
- Analysed the relationship between solar power, demand coverage,
  unused solar energy and unmet energy demand.
- Implemented automatic solar power requirement calculations
  for predefined demand coverage targets.
- Quantified the influence of weather conditions on required solar power.
- Exported solar power simulation results to CSV.
- Added six automated solar power study tests, bringing the
  total number of automated tests to 63.

#### Combined System Sizing and Pareto Analysis

- Compared 1,681 solar and battery configurations under two weather scenarios.
- Identified 372 configurations meeting the 95% target with variable weather and 12 Pareto-optimal configurations on the coarse grid.
- Refined the battery capacity search to 1 Wh steps between 400 W and 420 W of peak solar power.
- Added a configurable battery charging limit and evaluated five limits for two systems.
- Exported the combined, fine and charging power study results as CSV files.
- Added 25 automated tests, bringing the total to 88 passing tests.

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
Multi-day battery capacity parameter study:

```bash
python multi_day_capacity_study.py
```

This script performs 74 simulations and generates
the following output files:

- capacity_vs_coverage.png
- capacity_vs_unused_energy.png
- capacity_vs_unmet_energy.png
- multi_day_capacity_results.csv

Solar power parameter study:

```bash
python solar_power_study.py
```

This study evaluates 41 different solar power configurations
ranging from 100 W to 500 W under two weather scenarios,
resulting in 82 individual seven-day simulations.

The simulation automatically generates the following output files:

- solar_power_vs_coverage.png
- solar_power_vs_unused_energy.png
- solar_power_vs_unmet_energy.png
- solar_power_results.csv

The program also determines the minimum tested solar power
required to achieve demand coverage targets of 85%, 90%
and 95%, where achievable.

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

## Multi-Day Battery Capacity Study

A parameter study was conducted to investigate the
influence of battery capacity on energy demand coverage,
unused solar energy and unmet energy demand under
different weather conditions.

### Research Question

How does battery capacity influence the performance
of a standalone solar energy system under constant
and variable weather conditions?

### Hypothesis

Increasing battery capacity was expected to provide
greater benefits under variable weather conditions,
as additional storage could potentially compensate
for periods of reduced solar generation.

### Experimental Setup

| Parameter | Value |
|---|---:|
| Minimum battery capacity | 100 Wh |
| Maximum battery capacity | 1000 Wh |
| Capacity increment | 25 Wh |
| Initial battery energy | 50 Wh |
| Simulation duration | 7 days |
| Time resolution | 5 minutes |
| Maximum solar power | 120 W |
| Maximum charging power | 80 W |
| Maximum discharging power | 80 W |
| Charging efficiency | 95% |
| Discharging efficiency | 95% |
| Battery configurations | 37 |
| Weather scenarios | 2 |
| Total simulations | 74 |
| Total simulation steps | 149184 |

### Methodology

Each battery capacity was evaluated under two scenarios:

- Constant daily solar generation profiles.
- Variable daily solar generation using synthetic weather factors.

The initial battery energy was fixed at 50 Wh for all
configurations to ensure comparable starting conditions.

All other system parameters remained unchanged to
isolate the influence of battery capacity.

### Battery Capacity vs. Demand Coverage

![Battery Capacity vs Demand Coverage](capacity_vs_coverage.png)

Energy demand coverage increases with battery capacity
in both simulation scenarios until a plateau is reached.

| Battery Capacity | Without Weather | With Weather |
|---|---:|---:|
| 100 Wh | 50.78% | 43.29% |
| 200 Wh | 61.00% | 49.76% |
| 300 Wh | 71.21% | 55.60% |
| 400 Wh | 81.01% | 59.32% |
| 500 Wh | 89.69% | 60.76% |
| 600 Wh | 89.69% | 60.76% |
| 1000 Wh | 89.69% | 60.76% |

An automated analysis identified 500 Wh as the smallest
tested battery capacity achieving maximum demand
coverage in both scenarios.

Increasing battery capacity beyond 500 Wh provided
no additional improvement in demand coverage under
the simulated conditions.

### Battery Capacity vs. Unused Solar Energy

![Battery Capacity vs Unused Solar Energy](capacity_vs_unused_energy.png)

Increasing battery capacity reduced the amount of
unused solar energy in both scenarios.

| Battery Capacity | Without Weather | With Weather |
|---|---:|---:|
| 100 Wh | 3086.74 Wh | 1436.01 Wh |
| 200 Wh | 2349.90 Wh | 969.18 Wh |
| 300 Wh | 1613.06 Wh | 548.13 Wh |
| 400 Wh | 876.21 Wh | 250.35 Wh |
| 500 Wh | 146.14 Wh | 41.75 Wh |

Residual unused solar energy remained even at larger
battery capacities due to the maximum charging power
constraint of 80 W.

At peak solar generation, the available surplus power is:

$$
P_{surplus} = 120 - 30 = 90 \text{ W}
$$

The maximum charging power therefore limits solar
energy utilization during periods of high generation.

### Battery Capacity vs. Unmet Energy Demand

![Battery Capacity vs Unmet Energy Demand](capacity_vs_unmet_energy.png)

Increasing battery capacity reduced unmet energy demand
until the storage capacity plateau was reached.

| Battery Capacity | Without Weather | With Weather |
|---|---:|---:|
| 100 Wh | 3204.21 Wh | 3691.76 Wh |
| 200 Wh | 2539.21 Wh | 3270.45 Wh |
| 300 Wh | 1874.21 Wh | 2890.45 Wh |
| 400 Wh | 1236.03 Wh | 2648.52 Wh |
| 500 Wh | 671.27 Wh | 2554.40 Wh |

At a battery capacity of 500 Wh, unmet energy demand
remained significantly higher under variable weather
conditions.

The results demonstrate that additional battery storage
alone cannot compensate for insufficient solar energy
generation.

### Hypothesis Evaluation

The initial hypothesis suggested that increasing battery
capacity would provide greater benefits under variable
weather conditions.

The simulation results did not support this hypothesis
under the investigated conditions.

Increasing battery capacity from 100 Wh to 500 Wh
resulted in the following improvements:

| Scenario | Initial Coverage | Final Coverage | Improvement |
|---|---:|---:|---:|
| Without Weather | 50.78% | 89.69% | 38.91 pp |
| With Weather | 43.29% | 60.76% | 17.47 pp |

The abbreviation pp represents percentage points.

Under variable weather conditions, reduced solar
generation limits the amount of surplus energy
available for battery charging.

Consequently, additional storage capacity provides
a smaller improvement in energy demand coverage.

### Theoretical Maximum Demand Coverage

The theoretical upper limit of energy demand coverage
was calculated using the total available energy.

Assuming lossless energy storage and complete
utilization of generated solar energy:

$$
C_{max} \leq \frac{E_{solar} + E_{initial}}{E_{demand}}
\cdot 100
$$

For the variable weather scenario:

$$
C_{max} \leq \frac{4262.64 + 50}{6510} \cdot 100
$$

$$
C_{max} \leq 66.25\%
$$

The simulated maximum demand coverage was 60.76%.

The difference is attributable to battery losses,
unused solar energy and any energy remaining in
storage at the end of the simulation.

Even with unlimited storage capacity, the available
solar energy would be insufficient to achieve
100% demand coverage under these conditions.

### Engineering Conclusions

The parameter study identified three important
factors influencing system performance.

#### Battery Capacity

Additional storage capacity improves energy utilization
until the available surplus energy can be accommodated
within the system's operating constraints.

#### Charging Power

The maximum charging power limits the rate at which
surplus solar energy can be stored.

#### Solar Generation

Insufficient solar generation imposes an upper limit
on achievable energy demand coverage.

### Future Optimization Strategies

Potential improvements include:

- Increasing installed solar generation capacity.
- Investigating higher battery charging power limits.
- Reducing electrical energy consumption.
- Implementing intelligent load scheduling.
- Incorporating solar generation forecasts.

Future studies will investigate how these parameters
interact and influence overall system performance.

### Simulation Data Export

All numerical results of the battery capacity study
are exported to a CSV file for further analysis
and reproducibility.

The dataset contains 37 battery configurations
and results from 74 individual simulations.

The following quantities are included:

- Battery capacity
- Energy demand coverage
- Unused solar energy
- Unmet energy demand

Each performance metric is provided for both
simulation scenarios.

[View Complete Simulation Results (CSV)](multi_day_capacity_results.csv)

## Solar Power Parameter Study

### Objective

The objective of this study is to investigate how the maximum
solar generation power influences energy demand coverage,
unused solar energy and unmet energy demand under different
weather conditions.

### Simulation Parameters

| Parameter | Value |
|---|---:|
| Minimum solar power | 100 W |
| Maximum solar power | 500 W |
| Solar power increment | 10 W |
| Battery capacity | 512 Wh |
| Initial battery energy | 50 Wh |
| Maximum charging power | 80 W |
| Maximum discharging power | 80 W |
| Charging efficiency | 95% |
| Discharging efficiency | 95% |
| Simulation duration | 7 days |
| Time resolution | 5 minutes |
| Weather scenarios | 2 |
| Total simulations | 82 |
| Total simulation steps | 165,312 |

### Solar Power vs. Demand Coverage

![Solar Power vs. Demand Coverage](solar_power_vs_coverage.png)

Increasing solar power improves energy demand coverage in both
simulation scenarios. However, the marginal improvement decreases
as solar power increases.

### Solar Power vs. Unused Solar Energy

![Solar Power vs. Unused Solar Energy](solar_power_vs_unused_energy.png)

Unused solar energy increases significantly with higher solar
generation capacity due to limitations in battery storage,
charging power and instantaneous electrical demand.

### Solar Power vs. Unmet Energy Demand

![Solar Power vs. Unmet Energy Demand](solar_power_vs_unmet_energy.png)

Increasing solar power reduces unmet energy demand.
However, residual energy deficits remain even at the highest
investigated solar power.

### Results

Selected simulation results with variable weather conditions:

| Solar Power | Demand Coverage | Unused Energy | Unmet Demand |
|---:|---:|---:|---:|
| 300 W | 86.27% | 4616.34 Wh | 893.62 Wh |
| 400 W | 90.93% | 7838.68 Wh | 590.64 Wh |
| 500 W | 93.33% | 11220.89 Wh | 434.52 Wh |

### Required Solar Power Analysis

The minimum tested solar power required to achieve selected
demand coverage targets was determined automatically.

| Target Coverage | Without Weather | With Weather | Increase |
|---:|---:|---:|---:|
| 85% | 120 W | 290 W | 141.67% |
| 90% | 130 W | 380 W | 192.31% |
| 95% | Not reached | Not reached | N/A |

### Engineering Findings

- Increasing solar power results in diminishing marginal improvements
  in demand coverage.
- Variable weather conditions significantly increase the solar
  power required to achieve a given coverage target.
- Increasing solar power alone cannot eliminate all energy deficits
  under the investigated conditions.
- Significant amounts of unused solar energy can coexist with
  unmet energy demand due to temporal differences between
  generation and consumption.
- Battery capacity, charging power and initial battery energy
  influence the achievable demand coverage.

### Limitations and Further Investigation

The results are specific to the selected battery capacity,
initial battery energy, load profile and weather scenario.

The required solar power values are limited by the investigated
range and the 10 W increment.

A combined parameter study of solar power and battery capacity
is required to investigate their interaction and identify
suitable system configurations.

### Simulation Data

The complete simulation results are available in
[solar_power_results.csv](solar_power_results.csv).

## Combined Solar Power and Battery Capacity Study

How much battery storage does a solar system need to cover at least 95% of
weekly energy demand? GridSense tested 1,681 combinations under two weather
scenarios, for a total of 3,362 simulations. Each run covered seven days in
five-minute steps, starting with 50 Wh stored in the battery. The maximum
charging power was 80 W.

| Parameter | Minimum | Maximum | Step | Values |
|---|---:|---:|---:|---:|
| Peak solar power | 100 W | 500 W | 10 W | 41 |
| Battery capacity | 100 Wh | 1,100 Wh | 25 Wh | 41 |

The baseline used the same solar generation profile every day. The variable
weather scenario scaled daily generation by factors of 1.00, 0.80, 0.50,
0.25, 0.35, 0.75 and 1.00. Coverage is the percentage of total energy demand
supplied over the week.

### Weather and storage requirements

![Demand coverage by solar power and battery capacity with variable weather](combined_coverage_with_weather.png)

The black lines show combinations with approximately 85%, 90% and 95%
coverage. The sizing analysis uses 95% as its minimum. The dashed blue line
marks the smallest tested battery that reaches the highest coverage observed
at each solar power level.

![Demand coverage under uniform and variable daily solar generation](combined_parameter_comparison.png)

At 340 W, coverage stopped increasing at 575 Wh in the baseline and at
1,000 Wh with variable weather. A smaller 800 Wh battery already reached
95.15% with variable weather. The battery needed to meet the target can
therefore be smaller than the battery needed to reach the plateau.

![State of charge of a 1000 Wh battery at four solar power levels](battery_solar_comparison.png)

The shaded interval covers days four and five, when the daily generation
factors fell to 0.25 and 0.35. With a 1,000 Wh battery, the 330 W system
ran out of stored energy the following morning. The 340 W system retained
a small reserve. Higher solar power helped the battery recover between nights.

### Pareto optimisation at 95% coverage

With variable weather, 372 of the 1,681 configurations supplied at least 95%
of weekly demand. A system was excluded if another qualifying system used
no more solar power and no more battery capacity, with a smaller value for
at least one of the two. This left 12 Pareto-optimal systems on the tested grid.

![Feasible systems and the 12 points on the Pareto front](pareto_front.png)

| Peak solar power | Battery capacity | Weekly coverage |
|---:|---:|---:|
| 310 W | 925 Wh | 95.25% |
| 320 W | 875 Wh | 95.15% |
| 330 W | 850 Wh | 95.35% |
| 340 W | 800 Wh | 95.15% |
| 350 W | 775 Wh | 95.28% |
| 360 W | 725 Wh | 95.03% |
| 370 W | 700 Wh | 95.13% |
| 380 W | 675 Wh | 95.21% |
| 390 W | 650 Wh | 95.28% |
| 400 W | 625 Wh | 95.34% |
| 410 W | 575 Wh | 95.00% |
| 450 W | 550 Wh | 95.19% |

The threshold was applied before rounding. For example, the 410 W system
with 575 Wh achieved about 95.00165%. The connecting lines are visual guides.
Only the plotted points represent tested Pareto-optimal systems.

[Download the combined study results (CSV)](combined_parameter_results.csv)

## Fine Parameter Study

The fine study tested each solar power from 400 W to 420 W in 1 W steps.
For each power level, it searched from 550 Wh to 625 Wh in 1 Wh steps for
the first battery capacity that reached 95% coverage with variable weather.

![Coarse Pareto front and fine results from 400 W to 420 W](pareto_comparison.png)

| Peak solar power | Minimum battery capacity | Weekly coverage |
|---:|---:|---:|
| 400 W | 602 Wh | 95.0002% |
| 410 W | 575 Wh | 95.0017% |
| 420 W | 561 Wh | 95.0106% |

At 400 W, the coarse grid first met the target at 625 Wh. The finer grid
reduced this estimate by 23 Wh to 602 Wh. At 601 Wh, coverage fell to
94.9856%. These results show how the grid spacing affects sizing estimates.

[Download all 21 fine study results (CSV)](fine_parameter_results.csv)

## Maximum Charging Power Study

The study varied the battery's charging power limit for two systems while
keeping the seven-day weather profile and initial energy of 50 Wh fixed.

| Maximum charging power | 300 W solar, 512 Wh battery | 340 W solar, 800 Wh battery |
|---:|---:|---:|
| 40 W | 76.10% | 77.92% |
| 60 W | 84.98% | 90.18% |
| 80 W | 86.27% | 95.15% |
| 120 W | 86.27% | 95.39% |
| 160 W | 86.27% | 95.39% |

For the 340 W system, 80 W was the lowest tested charging limit that met
the 95% target. Increasing it to 120 W added about 0.25 percentage points
of coverage, calculated from the unrounded results. Increasing it again
to 160 W produced no further gain. The 300 W system stayed below 95%
for every charging limit tested.

[Download the charging power results (CSV)](charge_power_results.csv)

### Scope and limitations

These results describe a simulated week with a fixed load profile, weather
sequence and starting energy. A system close to 95% has little margin for a
change in demand or sunlight. The study does not establish annual reliability,
hardware performance or the lowest purchase cost.

## Software Architecture

GridSense follows a modular software architecture.
Individual components are separated into dedicated
Python modules to improve maintainability, reusability
and testability.

| File | Responsibility |
|---|---|
| solar_model.py | Solar power generation with configurable peak power and time-dependent electrical load profiles |
| battery_model.py | Models charging, discharging, energy losses and storage limits with configurable maximum charging power |
| weather_model.py | Weather factors and input validation |
| simulation.py | Single-day energy simulation |
| capacity_study.py | Battery capacity parameter study |
| multi_day_simulation.py | Runs a seven-day simulation with configurable weather, battery capacity, initial energy, peak solar power and charging power limit |
| multi_day_capacity_study.py | Multi-day battery capacity analysis, scenario comparison and CSV export |
| solar_power_study.py | Investigates the influence of solar power on demand coverage, unused solar energy and unmet energy demand under different weather conditions |
| combined_parameter_study.py | Compares solar and battery sizes across two weather scenarios, plots the results and exports the combined data |
| pareto_analysis.py | Finds non-dominated solar power and battery capacity pairs among systems that meet the coverage target |
| fine_parameter_study.py | Finds the first qualifying battery capacity at each solar power level from 400 W to 420 W |
| charge_power_study.py | Compares five charging power limits for two system configurations |

### Simulation Functions

The multi-day simulation is implemented using reusable
and configurable Python functions.

```python
run_simulation(
    use_weather=True,
    battery_capacity=BATTERY_CAPACITY,
    initial_battery_energy=150
)
```

The simulation accepts three configurable parameters.

| Parameter | Default | Description |
|---|---|---|
| use_weather | True | Enables weather-dependent solar generation |
| battery_capacity | 300 Wh | Maximum battery storage capacity |
| initial_battery_energy | 150 Wh | Initial stored energy |

The function returns a dictionary containing simulation
results, energy metrics and time-series data.

The plotting function generates and saves battery
state-of-charge diagrams.

```python
plot_simulation(results, title, filename)
```

Separating simulation logic from visualization enables
automated testing, parameter studies and reproducible
scenario comparisons.

The `maximum_charge_power` parameter sets the battery charging limit in watts.
It defaults to 80 W. The weekly simulation passes this value to the battery
model at each time step. The discharge power limit is independent of this setting.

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
| Battery capacity study | 5 | Passed |
| Solar power study | 6 | Passed |
| Pareto analysis | 10 | Passed |
| Battery charge limits | 7 | Passed |
| Weekly simulation with variable charge limits | 3 | Passed |
| Parameter study CSV exports | 5 | Passed |
| **Total** | **88** | **Passed** |

The latest test run passed all 88 tests. The Pareto tests check which systems
remain when solar power and battery capacity are minimised. The charge limit
tests cover battery behaviour, weekly demand coverage and energy conservation.

The export tests check all 1,681 combinations and their target flags, compare
selected weather results with new simulations and verify the 12 Pareto points.
For each of the 21 fine study results, they also check that reducing the
battery capacity by 1 Wh brings coverage below 95%.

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

### Battery Capacity Study Testing

Additional automated tests were implemented to verify
system behaviour across all 37 battery capacities
under both weather scenarios.

The following properties are tested:

- Energy conservation across all 74 simulations.
- Battery state of charge remains between 0% and 100%.
- Demand coverage does not decrease with increasing
  battery capacity.
- Unused solar energy does not increase with increasing
  battery capacity.
- Total energy demand remains constant at 6510 Wh.

The battery state-of-charge test evaluates 149258
individual state-of-charge values across all simulations.

These tests verify selected physical and mathematical
properties under the defined simulation conditions.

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

### Running the Parameter Studies

Run the following commands from the GridSense project directory. Close any
open plot windows to let the current script finish before starting the next one.

```bash
python combined_parameter_study.py
python fine_parameter_study.py
python charge_power_study.py
```

These scripts regenerate the study outputs in the project directory.
The automated export tests read the three saved CSV files. If an export
is missing, run the corresponding study before running the tests.

### Running the Tests

Execute the following command from the project directory:

    python -m unittest discover -v

### Validation Limitations

Automated tests verify selected mathematical and
software properties. Experimental validation against
physical hardware is still pending.