# Geometrically linear braced truss. The diagonal is NiTiSuperelastic.
# The caller sets result_csv and sources the generated parameter file first.
# Units: N, mm, MPa. This script is run by the OpenSees Tcl interpreter.
# It is not an OpenSeesPy model.

if {![info exists result_csv]} {
    puts "result_csv is not set"
    exit 1
}
if {![info exists niti_E]} {
    puts "the generated parameter file was not sourced"
    exit 1
}

wipe
model BasicBuilder -ndm 2 -ndf 2

node 1 0.0 0.0
node 2 $width_mm 0.0
node 3 0.0 $height_mm
node 4 $width_mm $height_mm

fix 1 1 1
fix 2 1 1

uniaxialMaterial Elastic 1 $elastic_E_MPa
uniaxialMaterial NiTiSuperelastic 2 $niti_E $niti_epsL $niti_sigmaMs $niti_sigmaMf $niti_sigmaAs $niti_sigmaAf $niti_Hf $niti_Hr

element truss 1 1 3 $elastic_area_mm2 1
element truss 2 2 4 $elastic_area_mm2 1
element truss 3 3 4 $elastic_area_mm2 1
element truss 4 1 4 $brace_area_mm2 2

timeSeries Linear 1
pattern Plain 1 1 {
    load 4 1.0 0.0
}

constraints Transformation
numberer RCM
system BandGeneral
test NormUnbalance 1.0e-8 30
algorithm Newton

proc record_row {step out} {
    set roof [nodeDisp 4 1]
    set shear [getTime]
    set stress [lindex [eleResponse 4 material 1 stress] 0]
    set strain [lindex [eleResponse 4 material 1 strain] 0]
    set zed [lindex [eleResponse 4 material 1 martensite] 0]
    set tangent [lindex [eleResponse 4 material 1 tangent] 0]
    set force [lindex [eleResponse 4 axialForce] 0]
    puts $out [format "%d,%.16e,%.16e,%.16e,%.16e,%.16e,%.16e,%.16e" $step $roof $shear $stress $strain $zed $tangent $force]
}

set out [open $result_csv w]
puts $out "step,roof_mm,base_shear_N,brace_stress_MPa,brace_strain,brace_z,brace_tangent_MPa,brace_force_N"
set step 0
set previous 0.0
record_row $step $out

foreach target $roofs {
    if {$target == $previous} {
        continue
    }
    set du [expr {$target - $previous}]
    integrator DisplacementControl 4 1 $du
    analysis Static
    set ok [analyze 1]
    if {$ok != 0} {
        puts "analyze failed at roof $target"
        close $out
        exit 1
    }
    incr step
    record_row $step $out
    set previous $target
}

close $out
puts "wrote $result_csv"
