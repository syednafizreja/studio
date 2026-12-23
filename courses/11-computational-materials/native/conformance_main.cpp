#include "niti_update.hpp"

#include <iostream>
#include <stdexcept>
#include <string>

namespace {

NitiParams classroom()
{
    return NitiParams{40000.0, 0.06, 380.0, 450.0, 180.0, 110.0, 70.0, 70.0};
}

int fail(const std::string& message)
{
    std::cerr << message << "\n";
    return 2;
}

int run_update()
{
    double values[9];
    for (double& value : values) {
        if (!(std::cin >> value)) {
            return fail("expected eight parameters and an initial fraction");
        }
    }
    NitiParams params{values[0], values[1], values[2], values[3], values[4], values[5], values[6], values[7]};
    double z = values[8];
    int count = 0;
    if (!(std::cin >> count) || count < 0) {
        return fail("expected a strain count");
    }
    std::cout.setf(std::ios::scientific);
    std::cout.precision(16);
    for (int index = 0; index < count; ++index) {
        double strain = 0.0;
        if (!(std::cin >> strain)) {
            return fail("missing strain");
        }
        NitiResult result{};
        std::string error;
        if (!niti_update(strain, z, params, result, error)) {
            std::cout << "invalid " << error << "\n";
            return 3;
        }
        z = result.z;
        std::cout << result.stress << " " << result.z << " " << result.tangent << "\n";
    }
    return 0;
}

int run_state()
{
    NitiPoint point;
    std::string error;
    if (!NitiPoint::make(classroom(), point, error)) {
        return fail(error);
    }
    auto require = [](bool condition, const char* message) {
        if (!condition) {
            throw std::runtime_error(message);
        }
    };
    try {
        require(point.set_trial_strain(0.02, error) == 0, "first trial");
        const double z_first = point.trial_z;
        require(point.set_trial_strain(0.021, error) == 0, "second trial");
        require(point.committed_z == 0.0, "second trial wrote the committed fraction");
        NitiResult from_origin{};
        require(niti_update(0.021, 0.0, point.params, from_origin, error), error.c_str());
        require(point.trial_z == from_origin.z, "repeated trial did not restart from the committed fraction");
        point.commit();
        require(point.committed_z == point.trial_z, "commit did not keep the trial fraction");
        const double committed = point.committed_z;
        require(point.set_trial_strain(0.012, error) == 0, "unload trial");
        require(point.committed_z == committed, "unload trial changed the committed fraction");
        point.revert();
        require(point.trial_z == committed, "revert did not restore the committed fraction");
        NitiPoint copy = point;
        require(copy.set_trial_strain(0.03, error) == 0, "copy trial");
        require(point.trial_z == committed, "the copy shared its fraction with the original");
        require(copy.trial_z != point.trial_z, "the copy did not move");
        const double frozen_z = point.committed_z;
        const double frozen_stress = point.committed_stress;
        require(point.set_trial_strain(std::nan(""), error) != 0, "a non-finite strain was accepted");
        require(point.committed_z == frozen_z && point.committed_stress == frozen_stress, "invalid trial corrupted the commit");
        require(point.trial_z == committed, "invalid trial replaced the previous trial");
        point.revert_to_start();
        require(point.committed_z == 0.0 && point.trial_z == 0.0, "revert to start left a fraction");
        require(point.trial_tangent == point.params.E, "revert to start lost the elastic tangent");
        NitiParams broken = classroom();
        broken.H_f = 10.0;
        NitiPoint rejected;
        require(!NitiPoint::make(broken, rejected, error), "inconsistent H_f was accepted");
        std::cout << "state_ok 1\n";
        std::cout << "loaded_z " << z_first << "\n";
        return 0;
    } catch (const std::runtime_error& error_message) {
        return fail(error_message.what());
    }
}

}  // namespace

int main(int argc, char** argv)
{
    if (argc != 2) {
        return fail("usage: niti_conformance update|state");
    }
    const std::string command = argv[1];
    if (command == "update") {
        return run_update();
    }
    if (command == "state") {
        return run_state();
    }
    return fail("unknown command");
}
