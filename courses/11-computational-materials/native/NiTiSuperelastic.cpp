#include "NiTiSuperelastic.h"

#include <Channel.h>
#include <Information.h>
#include <MaterialResponse.h>
#include <OPS_Globals.h>
#include <Vector.h>
#include <classTags.h>
#include <elementAPI.h>
#include <cmath>
#include <cstring>
#include <string>

void* OPS_NiTiSuperelastic()
{
    const int required = 9;
    if (OPS_GetNumRemainingInputArgs() != required) {
        opserr << "NiTiSuperelastic expects tag E eps_L sigma_Ms sigma_Mf sigma_As sigma_Af H_f H_r\n";
        return 0;
    }
    int tag = 0;
    int one = 1;
    if (OPS_GetIntInput(&one, &tag) != 0) {
        opserr << "NiTiSuperelastic: the tag is not an integer\n";
        return 0;
    }
    double data[8];
    int eight = 8;
    if (OPS_GetDoubleInput(&eight, data) != 0) {
        opserr << "NiTiSuperelastic: the eight material values are not finite numbers\n";
        return 0;
    }
    if (OPS_GetNumRemainingInputArgs() != 0) {
        opserr << "NiTiSuperelastic: extra arguments were not accepted\n";
        return 0;
    }
    NitiParams params{data[0], data[1], data[2], data[3], data[4], data[5], data[6], data[7]};
    std::string error;
    if (!niti_params_ok(params, error)) {
        opserr << "NiTiSuperelastic: " << error.c_str() << "\n";
        return 0;
    }
    return new NiTiSuperelastic(tag, params);
}

NiTiSuperelastic::NiTiSuperelastic(int tag, const NitiParams& params)
    : UniaxialMaterial(tag, MAT_TAG_NiTiSuperelastic)
{
    std::string error;
    if (!NitiPoint::make(params, point, error)) {
        opserr << "NiTiSuperelastic: " << error.c_str() << "\n";
    }
}

NiTiSuperelastic::NiTiSuperelastic()
    : UniaxialMaterial(0, MAT_TAG_NiTiSuperelastic)
{
}

NiTiSuperelastic::~NiTiSuperelastic() = default;

int NiTiSuperelastic::setTrialStrain(double strain, double strainRate)
{
    (void)strainRate;
    std::string error;
    const int status = point.set_trial_strain(strain, error);
    if (status != 0) {
        opserr << "NiTiSuperelastic: " << error.c_str() << "\n";
    }
    return status;
}

double NiTiSuperelastic::getStress()
{
    return point.trial_stress;
}

double NiTiSuperelastic::getTangent()
{
    return point.trial_tangent;
}

int NiTiSuperelastic::commitState()
{
    point.commit();
    return 0;
}

int NiTiSuperelastic::revertToLastCommit()
{
    point.revert();
    return 0;
}

int NiTiSuperelastic::revertToStart()
{
    point.revert_to_start();
    return 0;
}

UniaxialMaterial* NiTiSuperelastic::getCopy()
{
    NiTiSuperelastic* copy = new NiTiSuperelastic(this->getTag(), point.params);
    copy->point = point;
    return copy;
}

int NiTiSuperelastic::sendSelf(int commitTag, Channel& theChannel)
{
    Vector data(17);
    data(0) = static_cast<double>(this->getTag());
    data(1) = point.params.E;
    data(2) = point.params.eps_L;
    data(3) = point.params.sigma_Ms;
    data(4) = point.params.sigma_Mf;
    data(5) = point.params.sigma_As;
    data(6) = point.params.sigma_Af;
    data(7) = point.params.H_f;
    data(8) = point.params.H_r;
    data(9) = point.committed_strain;
    data(10) = point.committed_stress;
    data(11) = point.committed_z;
    data(12) = point.committed_tangent;
    data(13) = point.trial_strain;
    data(14) = point.trial_stress;
    data(15) = point.trial_z;
    data(16) = point.trial_tangent;
    return theChannel.sendVector(this->getDbTag(), commitTag, data);
}

int NiTiSuperelastic::recvSelf(int commitTag, Channel& theChannel, FEM_ObjectBroker&)
{
    Vector data(17);
    if (theChannel.recvVector(this->getDbTag(), commitTag, data) < 0) {
        return -1;
    }
    this->setTag(static_cast<int>(data(0)));
    NitiParams params{data(1), data(2), data(3), data(4), data(5), data(6), data(7), data(8)};
    std::string error;
    if (!NitiPoint::make(params, point, error)) {
        opserr << "NiTiSuperelastic::recvSelf: " << error.c_str() << "\n";
        return -1;
    }
    point.committed_strain = data(9);
    point.committed_stress = data(10);
    point.committed_z = data(11);
    point.committed_tangent = data(12);
    point.trial_strain = data(13);
    point.trial_stress = data(14);
    point.trial_z = data(15);
    point.trial_tangent = data(16);
    point.ready = true;
    return 0;
}

void NiTiSuperelastic::Print(OPS_Stream& stream, int flag)
{
    if (flag == OPS_PRINT_PRINTMODEL_JSON) {
        stream << "\t\t\t{";
        stream << "\"name\": \"" << this->getTag() << "\", ";
        stream << "\"type\": \"NiTiSuperelastic\", ";
        stream << "\"E\": " << point.params.E << ", ";
        stream << "\"eps_L\": " << point.params.eps_L << ", ";
        stream << "\"z\": " << point.trial_z << "}";
        return;
    }
    stream << "NiTiSuperelastic tag: " << this->getTag()
           << " one-dimensional isothermal rate-independent\n";
    stream << "  E: " << point.params.E << " eps_L: " << point.params.eps_L
           << " z: " << point.trial_z << " stress: " << point.trial_stress
           << " tangent: " << point.trial_tangent << "\n";
}

Response* NiTiSuperelastic::setResponse(const char** argv, int argc, OPS_Stream& output)
{
    if (argc > 0 && (std::strcmp(argv[0], "martensite") == 0 || std::strcmp(argv[0], "z") == 0)) {
        output.tag("UniaxialMaterialOutput");
        output.attr("matType", this->getClassType());
        output.attr("matTag", this->getTag());
        output.tag("ResponseType", "z");
        Response* response = new MaterialResponse(this, 20, 0.0);
        output.endTag();
        return response;
    }
    return UniaxialMaterial::setResponse(argv, argc, output);
}

int NiTiSuperelastic::getResponse(int responseID, Information& info)
{
    if (responseID == 20) {
        info.setDouble(point.trial_z);
        return 0;
    }
    return UniaxialMaterial::getResponse(responseID, info);
}
