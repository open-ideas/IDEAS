within ;
package IDEAS "Integrated District Energy Assessment Simulation"

annotation (
  uses(Modelica(version="4.0.0")),
  Icon(graphics={Bitmap(extent={{-100,-80},{100,80}}, fileName=
            "modelica://IDEAS/Resources/Images/IDEAS-logo-icon.png")}),
  version="4.0.0",
  versionDate="2025-09-03",
  dateModified="2025-09-03",
  conversion(
    // Release v0.3.0 declares version="0.2" in its package.mo
    from(version="0.2",
         to="1.0.0",
         script="modelica://IDEAS/Resources/Scripts/Conversion/ConvertIDEAS_from_0.3_to_1.0.mos"),
    from(version="2.2.1",
         to="3.0.0",
         script="modelica://IDEAS/Resources/Scripts/Conversion/ConvertIDEAS_from_2.2.1_to_3.0.0.mos"),
    from(version="4.0.0",
         to="5.0.0",
         script="modelica://IDEAS/Resources/Scripts/Conversion/ConvertIDEAS_from_4.0.0_to_5.0.0.mos")),
  Documentation(info="<html>
<p>
Licensed by KU Leuven and 3E.
</p>
<p>
Copyright &copy; 2013-2025, KU Leuven and 3E.
</p>
<p>
This Modelica package is <u>free</u> software and the use is completely at <u>your own risk</u>.
For license information, view our <a href=\"modelica://IDEAS.UsersGuide.License\">License</a>.
</p>
</html>"));
end IDEAS;
