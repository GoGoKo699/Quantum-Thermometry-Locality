#!/usr/bin/env python3
"""Check the scaled one-spin response and the physical cold-octave count law."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.fft import dst
from scipy.integrate import quad, simpson
from scipy.sparse import diags
from scipy.sparse.linalg import expm_multiply
from scipy.special import expit

from check_counting import verify_case


def detector_settings(field: float, octave: float) -> tuple[float, float, float]:
    eta = 1.0 / np.sqrt(4.0 - field**2)
    exchange = np.sqrt(eta / octave)
    reset = 1.0 / octave
    energy = reset * (1.0 + eta * field / 2.0)
    return exchange, reset, energy


def limit_slope(theta: float, scaled_time: float) -> float:
    """Integrate the signed susceptibility against the truncated response."""
    def weight(p):
        z = 1.0 + 1j * (p - 1.0)
        return abs(-np.expm1(-scaled_time * z) / z)**2

    def integrand(p):
        score = theta * p * expit(theta * p) * expit(-theta * p)
        return score * (weight(p) - weight(-p))

    return quad(integrand, 0.0, np.inf, epsabs=1e-10)[0] / (2.0 * np.pi)


def finite_response(field: float, octave: int, scaled_times: np.ndarray) -> dict:
    terminal_time = float(scaled_times[-1])
    tau = octave * terminal_time
    bath_sites = int(3 * tau) + 64
    exchange, reset, energy = detector_settings(field, octave)
    diagonal = np.r_[1j * energy - reset / 2, np.full(bath_sites, 1j * field)]
    bonds = -1j * np.r_[exchange, np.ones(bath_sites - 1)]
    adjoint = diags([bonds, diagonal, bonds], [-1, 0, 1], format="csr")
    sensor = np.zeros(bath_sites + 1, dtype=complex)
    sensor[0] = 1.0
    propagated = expm_multiply(
        adjoint, sensor, start=0.0, stop=tau, num=len(scaled_times)
    )
    indices = np.arange(1, bath_sites + 1)
    energies = field - 2.0 * np.cos(np.pi * indices / (bath_sites + 1))
    # DST-I gives the open-chain sine eigenvectors in the same order as energies.
    weights = np.abs(dst(propagated[:, 1:], type=1, axis=1, norm="ortho"))**2
    limiting_amplitude = np.exp((1j - 1.0) * scaled_times)
    response_error = np.linalg.norm(propagated[:, 0] - limiting_amplitude)
    response_error /= np.linalg.norm(limiting_amplitude)
    cases = []
    for theta in (1.0, 1.5, 2.0):
        scaled_energy = theta * octave * energies
        scores = scaled_energy * expit(scaled_energy) * expit(-scaled_energy)
        instantaneous = weights @ scores
        mean_slope = float(simpson(instantaneous, x=scaled_times))
        h = 1e-4
        occupation_difference = (
            expit(-scaled_energy * np.exp(-h)) - expit(-scaled_energy * np.exp(h))
        ) / (2.0 * h)
        finite_difference_slope = float(
            simpson(weights @ occupation_difference, x=scaled_times)
        )
        assert abs(mean_slope - finite_difference_slope) < 2e-8
        assert np.min(instantaneous[scaled_times >= 4]) > 0.024
        assert mean_slope / terminal_time > 0.02

        limit = limit_slope(theta, terminal_time)
        terminal_slope = float(instantaneous[-1])
        if octave == 128:
            assert abs(terminal_slope - limit) < 6e-4
            assert response_error < 0.006
        cases.append({
            "b_over_octave": theta,
            "mean_slope_per_scaled_time": mean_slope / terminal_time,
            "finite_difference_error": abs(mean_slope - finite_difference_slope),
            "terminal_slope": terminal_slope,
            "limit_terminal_slope": limit,
            "terminal_slope_error": abs(terminal_slope - limit),
        })
    return {
        "field": field,
        "octave": octave,
        "bath_sites": bath_sites,
        "relative_sensor_amplitude_error": float(response_error),
        "cases": cases,
    }


def small_spin_case(bath_sites: int, field: float, octave: int, theta: float) -> dict:
    exchange, reset, energy = detector_settings(field, octave)
    tau = 2.5 * octave
    result = verify_case(
        bath_sites, field, octave * theta, reset, tau, energy - field, exchange
    )
    assert result["variance"] <= result["mean"] + 1e-10
    assert result["mean"] <= reset * tau + 1e-10
    return {**result, "octave": octave, "exchange_strength": float(exchange)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Also save the JSON report.")
    arguments = parser.parse_args()
    scaled_times = np.linspace(0, 8, 161)
    responses = [
        finite_response(field, octave, scaled_times)
        for field in (-1.5, 0.0, 1.5)
        for octave in (8, 32, 128)
    ]
    small_spins = [
        small_spin_case(3, field, octave, theta)
        for field, octave, theta in ((0.0, 4, 1.0), (-1.5, 8, 1.5), (1.5, 8, 2.0))
    ]
    report = {
        "check": "cold_octave_counted_spin",
        "status": "passed",
        "scaled_times": [float(scaled_times[0]), float(scaled_times[-1])],
        "samples": len(scaled_times),
        "finite_responses": responses,
        "physical_count_distributions": small_spins,
    }
    encoded = json.dumps(report, indent=2)
    if arguments.output:
        arguments.output.parent.mkdir(parents=True, exist_ok=True)
        arguments.output.write_text(encoded + "\n", encoding="utf-8")
    print(encoded)


if __name__ == "__main__":
    main()
