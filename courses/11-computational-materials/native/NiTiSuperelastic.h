#ifndef NiTiSuperelastic_h
#define NiTiSuperelastic_h

#include <UniaxialMaterial.h>
#include "niti_update.hpp"

class NiTiSuperelastic : public UniaxialMaterial {
public:
    NiTiSuperelastic(int tag, const NitiParams& params);
    NiTiSuperelastic();
    ~NiTiSuperelastic() override;

    const char* getClassType() const override { return "NiTiSuperelastic"; }

    int setTrialStrain(double strain, double strainRate = 0.0) override;
    double getStrain() override { return point.trial_strain; }
    double getStress() override;
    double getTangent() override;
    double getInitialTangent() override { return point.params.E; }

    int commitState() override;
    int revertToLastCommit() override;
    int revertToStart() override;

    UniaxialMaterial* getCopy() override;

    int sendSelf(int commitTag, Channel& theChannel) override;
    int recvSelf(int commitTag, Channel& theChannel, FEM_ObjectBroker& theBroker) override;

    void Print(OPS_Stream& stream, int flag = 0) override;

    Response* setResponse(const char** argv, int argc, OPS_Stream& output) override;
    int getResponse(int responseID, Information& info) override;

    double martensite() const { return point.trial_z; }

private:
    NitiPoint point;
};

void* OPS_NiTiSuperelastic();

#endif
