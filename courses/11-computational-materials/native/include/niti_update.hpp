#pragma once

// One-dimensional isothermal NiTi update.
// This is the C++ transcription of academy_materials.superelastic.niti_update.
// It is not a three-dimensional transformation law and it does not take temperature or rate.

#include <cmath>
#include <string>

struct NitiParams {
    double E;
    double eps_L;
    double sigma_Ms;
    double sigma_Mf;
    double sigma_As;
    double sigma_Af;
    double H_f;
    double H_r;
};

struct NitiResult {
    double stress;
    double z;
    double tangent;
};

inline bool niti_params_ok(const NitiParams& params, std::string& error)
{
    const double values[] = {
        params.E, params.eps_L, params.sigma_Ms, params.sigma_Mf,
        params.sigma_As, params.sigma_Af, params.H_f, params.H_r};
    for (double value : values) {
        if (!std::isfinite(value)) {
            error = "parameters must be finite";
            return false;
        }
    }
    if (!(params.E > 0.0)) {
        error = "E must be positive";
        return false;
    }
    if (!(params.eps_L > 0.0)) {
        error = "eps_L must be positive";
        return false;
    }
    if (!(params.H_f > 0.0)) {
        error = "forward hardening H_f must be positive";
        return false;
    }
    if (!(params.H_r > 0.0)) {
        error = "reverse hardening H_r must be positive";
        return false;
    }
    if (!(std::abs(params.H_f - (params.sigma_Mf - params.sigma_Ms)) <= 1e-9)) {
        error = "H_f must equal sigma_Mf - sigma_Ms";
        return false;
    }
    if (!(std::abs(params.H_r - (params.sigma_As - params.sigma_Af)) <= 1e-9)) {
        error = "H_r must equal sigma_As - sigma_Af";
        return false;
    }
    if (!(params.sigma_Ms > params.sigma_As)) {
        error = "sigma_Ms must be greater than sigma_As";
        return false;
    }
    error.clear();
    return true;
}

inline bool niti_update(double eps_new, double z_n, const NitiParams& params, NitiResult& out, std::string& error)
{
    if (!std::isfinite(eps_new) || !std::isfinite(z_n)) {
        error = "strain and z_n must be finite";
        return false;
    }
    if (!niti_params_ok(params, error)) {
        return false;
    }
    if (!(z_n >= -1.0 && z_n <= 1.0)) {
        error = "z_n must lie in [-1, 1]";
        return false;
    }

    double sigma_tr = params.E * (eps_new - params.eps_L * z_n);
    double s_tr = sigma_tr >= 0.0 ? 1.0 : -1.0;
    double s_n = z_n >= 0.0 ? 1.0 : -1.0;

    if (std::abs(z_n) > 0.0) {
        double xi_n = std::abs(z_n);
        double sigma_r = params.sigma_Af + params.H_r * xi_n;
        if (s_n * sigma_tr < sigma_r) {
            double dxi_rev = (sigma_r - s_n * sigma_tr) / (params.E * params.eps_L + params.H_r);
            if (dxi_rev < xi_n) {
                double z_new = s_n * (xi_n - dxi_rev);
                out.z = z_new;
                out.stress = params.E * (eps_new - params.eps_L * z_new);
                out.tangent = (params.E * params.H_r) / (params.E * params.eps_L + params.H_r);
                error.clear();
                return true;
            }
            z_n = 0.0;
            sigma_tr = params.E * eps_new;
            s_tr = sigma_tr >= 0.0 ? 1.0 : -1.0;
            s_n = 1.0;
        }
    }

    double xi_n = std::abs(z_n);
    double sigma_f = params.sigma_Ms + params.H_f * xi_n;
    if (xi_n < 1.0 && std::abs(sigma_tr) > sigma_f && (z_n == 0.0 || s_tr == s_n)) {
        double dxi_fwd = (std::abs(sigma_tr) - sigma_f) / (params.E * params.eps_L + params.H_f);
        double z_new;
        if (xi_n + dxi_fwd < 1.0) {
            z_new = s_tr * (xi_n + dxi_fwd);
            out.tangent = (params.E * params.H_f) / (params.E * params.eps_L + params.H_f);
        } else {
            z_new = s_tr;
            out.tangent = params.E;
        }
        out.z = z_new;
        out.stress = params.E * (eps_new - params.eps_L * z_new);
        error.clear();
        return true;
    }

    out.stress = sigma_tr;
    out.z = z_n;
    out.tangent = params.E;
    error.clear();
    return true;
}

struct NitiPoint {
    NitiParams params{};
    double committed_strain = 0.0;
    double committed_stress = 0.0;
    double committed_z = 0.0;
    double committed_tangent = 0.0;
    double trial_strain = 0.0;
    double trial_stress = 0.0;
    double trial_z = 0.0;
    double trial_tangent = 0.0;
    bool ready = false;

    static bool make(const NitiParams& input, NitiPoint& point, std::string& error)
    {
        if (!niti_params_ok(input, error)) {
            return false;
        }
        point = NitiPoint{};
        point.params = input;
        point.committed_tangent = input.E;
        point.trial_tangent = input.E;
        point.ready = true;
        error.clear();
        return true;
    }

    int set_trial_strain(double strain, std::string& error)
    {
        if (!ready) {
            error = "material is not initialised";
            return -1;
        }
        NitiResult result{};
        if (!niti_update(strain, committed_z, params, result, error)) {
            return -1;
        }
        trial_strain = strain;
        trial_stress = result.stress;
        trial_z = result.z;
        trial_tangent = result.tangent;
        error.clear();
        return 0;
    }

    void commit()
    {
        committed_strain = trial_strain;
        committed_stress = trial_stress;
        committed_z = trial_z;
        committed_tangent = trial_tangent;
    }

    void revert()
    {
        trial_strain = committed_strain;
        trial_stress = committed_stress;
        trial_z = committed_z;
        trial_tangent = committed_tangent;
    }

    void revert_to_start()
    {
        committed_strain = 0.0;
        committed_stress = 0.0;
        committed_z = 0.0;
        committed_tangent = params.E;
        trial_strain = 0.0;
        trial_stress = 0.0;
        trial_z = 0.0;
        trial_tangent = params.E;
    }
};
