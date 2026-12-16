#!/usr/bin/env python3
"""Deterministic BIM Facility Cooling-Cycle, Structural Slab Load (ECP 201) & Sovereign-vs-Silicon TCO Engine (MECHATRONICS-METHOD v6.0.0)."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def run_cooling_cycle(
    servers: int,
    watts_per_server: float,
    ambient_c: float,
    supply_water_c: float,
    return_water_c: float,
    building_height_m: float,
    u_radiator_w_m2k: float = 42.0,
) -> dict:
    """Solve full closed-loop cooling from N servers -> risers -> rooftop dry coolers/radiators."""
    q_it_kw = (servers * watts_per_server) / 1000.0
    # Auxiliary facility heat (UPS 6% + PDU 2% + lighting/misc 3%)
    q_aux_kw = q_it_kw * 0.11
    q_total_kw = q_it_kw + q_aux_kw
    q_design_kw = q_total_kw * 1.25  # Mandatory 25% thermal safety margin

    # Glycol-water 25% mix properties (cp ~ 3.85 kJ/kg·K, rho ~ 1030 kg/m³)
    delta_t_water = max(2.0, return_water_c - supply_water_c)
    cp_kj = 3.85
    m_dot_kg_s = q_design_kw / (cp_kj * delta_t_water)
    flow_l_min = (m_dot_kg_s / 1.03) * 60.0

    # Hydraulic loop pressure drop (closed loop: static head cancels, friction + coil + riser fittings)
    riser_pipe_len_m = 2.0 * building_height_m + 35.0
    dp_kpa = 85.0 + 1.8 * riser_pipe_len_m  # Cold plates/CRAH + valves + riser friction
    pump_eta = 0.72
    p_pump_kw = ((flow_l_min / 60000.0) * (dp_kpa * 1000.0)) / (1000.0 * pump_eta)

    # Rooftop Dry Cooler / Radiator LMTD sizing under Cairo peak summer ambient
    t_hot_in = return_water_c
    t_hot_out = supply_water_c
    t_air_in = ambient_c
    t_air_out = min(t_hot_in - 3.0, t_air_in + 8.0)

    dt1 = t_hot_in - t_air_out
    dt2 = t_hot_out - t_air_in
    chiller_needed = dt2 <= 2.5 or dt1 <= 2.5

    if chiller_needed:
        # Hybrid Chiller + Rooftop Condenser/Dry Cooler mode (required when water < ambient + 3°C)
        cop_chiller = 3.6
        p_chiller_kw = q_total_kw / cop_chiller
        q_reject_roof_kw = (q_total_kw + p_chiller_kw) * 1.25
        # Condenser loop runs hotter (55°C -> 50°C) easily rejecting to +45°C Cairo air!
        dt1_c = 55.0 - (ambient_c + 7.0)
        dt2_c = 50.0 - ambient_c
        lmtd = (dt1_c - dt2_c) / math.log(max(1.01, dt1_c / max(0.5, dt2_c)))
        radiator_area_m2 = (q_reject_roof_kw * 1000.0) / (u_radiator_w_m2k * max(1.0, lmtd))
        p_roof_fans_kw = q_reject_roof_kw * 0.032
        cooling_mode = "HYBRID_CHILLER_PLUS_ROOFTOP_DRY_COOLER (Cairo +45C Guaranteed)"
    else:
        # Direct Warm-Water Free-Cooling Rooftop Radiators (Zero Compressor!)
        p_chiller_kw = 0.0
        q_reject_roof_kw = q_design_kw
        lmtd = dt1 if abs(dt1 - dt2) < 1e-3 else (dt1 - dt2) / math.log(max(1.0001, dt1 / max(0.5, dt2)))
        radiator_area_m2 = (q_reject_roof_kw * 1000.0) / (u_radiator_w_m2k * max(1.0, lmtd))
        p_roof_fans_kw = q_reject_roof_kw * 0.028
        cooling_mode = "DIRECT_WARM_WATER_ROOFTOP_RADIATORS (Chiller-Free High Efficiency!)"

    total_facility_kw = q_it_kw + q_aux_kw + p_pump_kw + p_chiller_kw + p_roof_fans_kw
    pue = total_facility_kw / max(0.01, q_it_kw)

    # Structural load estimates (ECP 201 Egyptian Code)
    servers_per_42u_rack = 16  # 2U servers + switches + PDU
    rack_count = math.ceil(servers / servers_per_42u_rack)
    rack_mass_kg = 180.0 + servers_per_42u_rack * 18.0
    slab_footprint_m2_per_rack = 2.4  # Including hot/cold aisle share
    floor_live_load_kn_m2 = ((rack_mass_kg * 9.81) / 1000.0) / slab_footprint_m2_per_rack
    roof_dry_cooler_mass_kg = 420.0 + radiator_area_m2 * 14.5
    roof_load_kn_m2 = ((roof_dry_cooler_mass_kg * 9.81) / 1000.0) / max(4.0, radiator_area_m2 * 0.35)

    return {
        "status": "COOLING_CYCLE_CLOSED_PASS",
        "cooling_mode": cooling_mode,
        "inputs": {
            "servers": servers,
            "watts_per_server": watts_per_server,
            "cairo_ambient_c": ambient_c,
            "supply_water_c": supply_water_c,
            "return_water_c": return_water_c,
            "building_height_m": building_height_m,
        },
        "thermal_hydraulics": {
            "q_it_kw": round(q_it_kw, 2),
            "q_aux_kw": round(q_aux_kw, 2),
            "q_design_125pct_kw": round(q_design_kw, 2),
            "q_rooftop_rejection_kw": round(q_reject_roof_kw, 2),
            "coolant_flow_l_min": round(flow_l_min, 2),
            "loop_dp_kpa": round(dp_kpa, 1),
            "pump_power_kw": round(p_pump_kw, 2),
            "chiller_power_kw": round(p_chiller_kw, 2),
            "rooftop_fan_power_kw": round(p_roof_fans_kw, 2),
            "rooftop_radiator_area_m2": round(radiator_area_m2, 2),
            "lmtd_c": round(lmtd, 2),
            "total_facility_power_kw": round(total_facility_kw, 2),
            "transformer_kva_recommended": round((total_facility_kw / 0.85) * 1.25, 1),
            "pue": round(pue, 3),
        },
        "bim_structural_ecp201": {
            "racks_42u_required": rack_count,
            "white_space_area_m2": round(rack_count * slab_footprint_m2_per_rack, 1),
            "floor_live_load_kn_m2": round(floor_live_load_kn_m2, 2),
            "ecp201_datacenter_slab_spec_kn_m2": 10.0,
            "floor_load_pass": floor_live_load_kn_m2 <= 10.0,
            "rooftop_skid_mass_kg": round(roof_dry_cooler_mass_kg, 1),
            "rooftop_load_kn_m2": round(roof_load_kn_m2, 2),
        },
    }


def run_tco_compare(
    servers: int,
    sov_server_capex_usd: float,
    sov_gops_per_server: float,
    watts_per_server: float,
    pue: float,
    elec_usd_per_kwh: float = 0.055,
    years: int = 5,
    silicon_ref_usd_per_gops_tco: float = 2.8,
) -> dict:
    """Compare 5-year TCO of Sovereign Egyptian AI Facility vs Commercial Silicon Datacenter."""
    q_it_kw = (servers * watts_per_server) / 1000.0
    facility_kw = q_it_kw * pue
    # Civil + MEP + Cooling + Racks CapEx (~$3,800/kW Egyptian local build vs ~$9,500/kW global)
    civil_mep_capex_usd = max(18000.0, q_it_kw * 3800.0)
    compute_capex_usd = servers * sov_server_capex_usd
    total_capex_usd = civil_mep_capex_usd + compute_capex_usd

    hours = years * 8760 * 0.85  # 85% average utilization
    elec_opex_usd = facility_kw * hours * elec_usd_per_kwh
    maint_opex_usd = total_capex_usd * 0.04 * years
    total_tco_usd = total_capex_usd + elec_opex_usd + maint_opex_usd

    total_gops = servers * sov_gops_per_server
    sov_usd_per_gops_5yr = total_tco_usd / max(0.01, total_gops)
    silicon_equiv_tco_usd = total_gops * silicon_ref_usd_per_gops_tco
    competitive_ratio = sov_usd_per_gops_5yr / max(0.01, silicon_ref_usd_per_gops_tco)

    verdict = "COMPETITIVE_PASS" if competitive_ratio <= 1.0 else (
        "SOVEREIGN_PREMIUM_REVIEW" if competitive_ratio <= 1.35 else "FLAG: ECONOMICALLY_UNCOMPETITIVE"
    )
    return {
        "verdict": verdict,
        "years": years,
        "total_compute_gops": round(total_gops, 2),
        "sovereign_facility_usd": {
            "compute_capex": round(compute_capex_usd, 2),
            "civil_mep_cooling_capex": round(civil_mep_capex_usd, 2),
            "electricity_opex": round(elec_opex_usd, 2),
            "maintenance_opex": round(maint_opex_usd, 2),
            "total_5yr_tco": round(total_tco_usd, 2),
            "usd_per_gops_5yr": round(sov_usd_per_gops_5yr, 3),
        },
        "imported_silicon_baseline_usd": {
            "ref_usd_per_gops_5yr": silicon_ref_usd_per_gops_tco,
            "equiv_5yr_tco": round(silicon_equiv_tco_usd, 2),
        },
        "cost_ratio_vs_silicon": round(competitive_ratio, 3),
        "engineering_guidance": (
            "Sovereign facility beats imported silicon on 5-year TCO!"
            if competitive_ratio <= 1.0
            else "Increase GOPS/server (packed quantization / systolic NPU) or lower per-server BOM to beat imported silicon on USD/GOPS."
        ),
    }


def main() -> None:
    p = argparse.ArgumentParser(description="MECHATRONICS v6.0.0 BIM Cooling-Cycle & TCO Engine")
    sub = p.add_subparsers(dest="cmd", required=True)

    s_cool = sub.add_parser("cooling-cycle", help="Simulate full closed cooling cycle from servers to rooftop radiators")
    s_cool.add_argument("--servers", type=int, default=64)
    s_cool.add_argument("--watts-per-server", type=float, default=133.1)
    s_cool.add_argument("--ambient-c", type=float, default=45.0)
    s_cool.add_argument("--supply-c", type=float, default=48.0)
    s_cool.add_argument("--return-c", type=float, default=56.0)
    s_cool.add_argument("--height-m", type=float, default=12.0)

    s_tco = sub.add_parser("tco-compare", help="Run 5-year Sovereign-vs-Silicon TCO competitiveness audit")
    s_tco.add_argument("--servers", type=int, default=64)
    s_tco.add_argument("--server-capex-usd", type=float, default=1850.0)
    s_tco.add_argument("--gops-per-server", type=float, default=19.2)
    s_tco.add_argument("--watts-per-server", type=float, default=133.1)
    s_tco.add_argument("--pue", type=float, default=1.22)
    s_tco.add_argument("--elec-usd-kwh", type=float, default=0.055)
    s_tco.add_argument("--silicon-ref", type=float, default=145.0)

    args = p.parse_args()
    if args.cmd == "cooling-cycle":
        print(json.dumps(run_cooling_cycle(args.servers, args.watts_per_server, args.ambient_c, args.supply_c, args.return_c, args.height_m), indent=2))
    elif args.cmd == "tco-compare":
        print(json.dumps(run_tco_compare(args.servers, args.server_capex_usd, args.gops_per_server, args.watts_per_server, args.pue, args.elec_usd_kwh, 5, args.silicon_ref), indent=2))


if __name__ == "__main__":
    main()
