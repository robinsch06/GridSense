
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

Phase 1: Project setup and energy system simulation.

## Development Log

December 2026 - Project initiated and development
environment configured.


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

The current simulation assumes identical daily solar generation and consumption profiles. Realistic weather variability and experimental hardware validation will be introduced in future development stages.

## Software Testing and Validation

GridSense includes an automated test suite using Python's
built-in unittest framework.

### Test Coverage

| Component | Tests | Status |
|---|---:|---|
| Battery model | 10 | Passed |
| Solar generation model | 7 | Passed |
| Electrical load model | 6 | Passed |
| Input validation | 8 | Passed |
| Total | 31 | Passed |

### Input Validation

The battery model rejects invalid numerical inputs,
including negative energy levels, invalid capacities,
non-positive time steps and non-finite values.

### Regression Testing

The seven-day simulation was repeated after implementing
input validation. All reported numerical results remained
unchanged, and the energy conservation check passed.

### Running the Tests

Execute the following command from the project directory:

    python -m unittest discover -v

### Limitations

The current tests verify selected mathematical and
software properties. Experimental validation against
physical hardware is still pending.