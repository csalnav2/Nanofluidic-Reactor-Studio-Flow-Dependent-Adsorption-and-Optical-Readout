# Selective derivations: transport, binding, and readout

This document exposes the model relationships needed to interpret the summary. It does not expose the original solver, parameter set, numerical implementation, or calibration routines. No expression here is fitted to physical measurements.

## 1. Flow and available time

For modeled circular bore d, cross-sectional area A = πd²/4, wetted perimeter P = πd, and channel length L. For mean speed U:

$$Q=UA,\qquad t_\mathrm{ref}=L/U.$$

One time window delivers a single channel volume for constant open flow because Q t_ref = UA(L/U) = AL. The reference speed is defined from the assumed straight length and nominal transit label, not inferred from a measured flow–pressure curve. In a closed torus, L/U is only a nominal lap time for a bolus; dispersion can spread transit around it.

## 2. Conservative wall exchange

On a short section of length dz, net axial transport is the incoming minus outgoing flux through A, while the adsorbing wall area is P dz. Writing the axial flux density as J = UC − D ∂C/∂z gives

$$
\partial_t C=-\partial_z J-\frac{P}{A}\sum_j w_j\,\partial_t\Gamma_j.
$$

C is the cross-section-averaged concentration, D is the axial diffusivity, and Γ_j is loading per area on an effective wall population with area weight w_j. The wall terms cancel against the gain in surface inventory when the liquid and wall balances are summed. Thus the open balance is initially present mass plus injected mass equals dissolved plus bound plus outlet mass, with no outlet for a closed-ring bolus. This is a reduced one-dimensional model, not a curvature-resolved flow calculation.

## 3. Capture fraction and net uptake

For these initially unbound runs, inventory produced in the window is N_bound:

$$
f_\mathrm{capture}=\frac{N_\mathrm{bound}}{N_\mathrm{dose}},\qquad
\overline{\dot N}_\mathrm{net}=\frac{N_\mathrm{bound}}{t_\mathrm{ref}}.
$$

For open flow N_dose = Q C_feed t_ref, hence net uptake = f_capture Q C_feed. Increasing Q can more than offset a smaller captured fraction. The CSV's bound percentage is 100 times the fraction. For bolus rows the denominator is the initially loaded amount instead, so the reported loading divided by nominal-lap time is not continuous-feed throughput.

## 4. An equilibrium law is not a transient law

For one reversible site with capacity Γ_max, local model wall concentration C_w and rates k_on and k_off,

$$
\dot\Gamma=k_\mathrm{on}C_w(\Gamma_\mathrm{max}-\Gamma)-k_\mathrm{off}\Gamma.
$$

At equilibrium C_w = C_e for this reduced model; setting the derivative to zero gives Γ_eq = Γ_max C_e/(K_D + C_e) with K_D = k_off/k_on. This specific-site Langmuir result does not imply that combined specific and nonspecific binding follows a single isotherm. A Freundlich fit Γ_eq = K_F C_e^(1/n) is an empirical comparison, not a finite-capacity law or a time model.

## 5. How a moving tracer can look like binding

A conceptual signal decomposition is I_i(t) = b_i + a_i C_i(t) + c_i Γ_i(t). Even if Γ_i = 0, comparing spot A at t with B at t+δ yields a signal difference if the free tracer changes over that interval. Swapping scan order and using a nonbinding tracer can expose the discrepancy. A laser-on blank helps separate scatter and autofluorescence; a known positive control tests whether correction preserves real signal. This expression and the associated synthetic control do not establish experimental detection sensitivity.
