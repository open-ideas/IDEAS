within IDEAS;
package UsersGuide "User's Guide"
extends Modelica.Icons.Information;

class Acknowledgements "Acknowledgements"
  extends Modelica.Icons.Information;
  annotation (Documentation(info="<html>
<p>
The IDEAS library was originally developed by KU Leuven and 3E, and is currently developed and maintained by the
<a href=\"https://www.mech.kuleuven.be/en/tme/research/thermal_systems\">Thermal Systems Simulation (The SySi)</a> research group of KU Leuven.
The library includes significant contributions by the <a href=\"https://bwk.kuleuven.be/bwf\">Building Physics and Sustainable Design Section</a> of KU Leuven,
the <a href=\"https://www.ugent.be/ea/architectuur/en/research/research-groups/building-physics\">Building Physics Research Group</a> of UGent,
<a href=\"https://ibpsa.github.io/project1\">IBPSA project 1</a>, <a href=\"http://www.iea-annex60.org\">IEA EBC Annex 60 project</a>,
and the <a href=\"https://www.esat.kuleuven.be/electa\">Electrical Energy Systems and Applications Section</a> of KU Leuven.
</p>
<p>
The IDEAS library extends from the <a href=\"https://github.com/ibpsa/modelica-ibpsa\">Modelica IBPSA library</a> and has a particular focus on the development of detailed building models. 
It is one of the four sister libraries that extend from the core Modelica IBPSA library, alongside <a href=\"https://github.com/RWTH-EBC/AixLib\">AixLib</a>,
<a href=\"https://github.com/lbl-srg/modelica-buildings\">Modelica Buildings</a>, and <a href=\"https://github.com/UdK-VPT/BuildingSystems\">BuildingSystems</a>.
</p>
<h4>Funding</h4>
<p>
Many contributors have been financially supported for their contributions to IDEAS. 
Therefore, the authors acknowledge the financial support of:
</p>
<ul>
<li>
The European Commission and the Province of Vlaams-Brabant (2025-2028), through the research grant of Jelger Jansen, and the INTERREG North-West Europe ‘E2-CUTIES’ project (NWE0400543) 
</li>
<li>
The European Commission (2024-2028), through the PhD scholarship of Anna Dell'Isola, and the Horizon Europe 'HeriTACE' project (no. 101138672)
</li>
<li>
The European Commission (2024-2028), through the PhD scholarship of Louis Hermans, the research grant of Lone Meertens, and the Horizon Europe 'SEEDS' project (no. 101138211) 
</li>
<li>
The Agency for Innovation by Science and Technology in Flanders (VLAIO), through the research grant of Klaas De Jonge (HBC.2023.0488)
</li>
<li>
KU Leuven (2021-2025), through the PhD scholarship of Lucas Verleyen, the research grant of Javier Arroyo, and the 'TECHPED' project (C24M/021/21)
</li>
<li>
Research Foundation Flanders (FWO) (2020-2024), through the PhD scholarship of Jelger Jansen (1SC9721N|1SC9723N)
</li>
<li>
KU Leuven (2019-2021), through the research grant of Filip Jorissen, and the C3 project (C32/18/063)
</li>
<li>
Research Foundation Flanders (FWO) (2019-2023), through the PhD scholarship of Klaas De Jonge (1SA7619N)
</li>
<li>
The European Commission (2016-2021), through the research grant of Filip Jorissen and Damien Picard, and the Horizon 2020 'MPC-:GT - hybridGEOTABS' project (no. 723649)
</li>
<li>
The European Commisson, the European Regional Development Fund (ERDF), Flanders Innovation and Entrepreneurship, and the Province of Limburg (2015-2018), through the research grant of Glenn Reynders
and the 'EFRO-SALK GeoWatt' project
</li>
<li>
The Agency for Innovation by Science and Technology in Flanders (IWT-VLAIO) (2014-2018), through the research grant of Arnout Aertgeerts, and the 'Living Lab De Schipjes’ project
</li>
<li>
The Agency for Innovation by Science and Technology in Flanders (IWT) (2014-2017), through the PhD scholarship of Filip Jorisson (no. 131012)
</li>
<li>
The European Commission (2012-2015), through the PhD scholarship of Roel De Coninck, and the FP7 ‘PerformancePlus’ project (FP7-308991-2)
</li>
<li>
The Agency for Innovation by Science and Technology in Flanders (IWT) and WTCB (2011-2016), through the IWT-VIS 'Smart Geotherm' project
</li>
<li>
VITO (Flemish Institute for Technological Developments) (2011-2015), through the PhD scholarship of Glenn Reynders
</li>
<li>
3E (2010-2014), through co-funding the PhD scholarship of Roel De Coninck
</li>
<li>
The KU Leuven Energy Institute (2010-2014), through the PhD scholarships of Ruben Baetens, Roel De Coninck, Juan van Roy and Bart Verbruggen, and the ‘Optimal Energy Networks in Buildings' project
</li>
</ul>
<h4>Contributors</h4>
<p>
The following people have contributed to the <code>IDEAS</code> code.
</p>
<ul>
<li><a href=\"https://www.linkedin.com/in/arnoutaertgeerts\">Arnout Aertgeerts</a></li>
<li><a href=\"https://www.linkedin.com/in/javier-arroyo-bastida\">Javier Arroyo</a></li>
<li><a href=\"https://www.linkedin.com/in/rubenbaetens\">Ruben Baetens</a></li>
<li><a href=\"https://www.linkedin.com/in/ian-beausoleil-morrison-0a84131b3\">Ian Beausoleil-Morrison</a></li>
<li><a href=\"https://www.linkedin.com/in/roel-de-coninck-3647596\">Roel De Coninck</a></li>
<li><a href=\"https://www.linkedin.com/in/klaas-de-jonge-61917016a\">Klaas De Jonge</a></li>
<li><a href=\"https://www.linkedin.com/in/annadellisola\">Anna Dell'Isola</a></li>
<li><a href=\"https://www.linkedin.com/in/louis-hermans-850317154\">Louis Hermans</a></li>
<li><a href=\"https://www.linkedin.com/in/jelger-jansen\">Jelger Jansen</a></li>
<li><a href=\"https://www.linkedin.com/in/filip-jorissen-19a26437\">Filip Jorissen</a></li>
<li><a href=\"https://www.linkedin.com/in/lone-meertens-21678b214\">Lone Meertens</a></li>
<li><a href=\"https://www.linkedin.com/in/damien-picard-5ab507139\">Damien Picard</a></li>
<li><a href=\"https://www.linkedin.com/in/glennreynders\">Glenn Reynders</a></li>
<li><a href=\"https://www.linkedin.com/in/juanvanroy\">Juan van Roy</a></li>
<li><a href=\"https://www.linkedin.com/in/bverbruggen\">Bart Verbruggen</a></li>
<li><a href=\"https://www.linkedin.com/in/lucas-verleyen\">Lucas Verleyen</a></li>
</ul>
<p>
Furthermore, a large part of the code was originally developed within
the <a href=\"http://www.iea-annex60.org\">IEA EBC Annex 60 project</a>,
which has been continued as <a href=\"https://ibpsa.github.io/project1\">IBPSA project 1</a>. 
Many people have contributed to these projects.
</p>
</html>"));
end Acknowledgements;

class Contact "Contact"
  extends Modelica.Icons.Contact;
  annotation(Documentation(info="<html>
<p>
The IDEAS library is maintained by the Thermal Systems Simulation (The SySi) research group, led by Prof. Lieve Helsen
</p>
<p style=\"margin-left: 30px;\">
Thermal Systems Simulation research group<br/>
Department of Mechanical Engineering<br/>
Celestijnenlaan 300<br/>
3001 Heverlee<br/>
Belgium<br/>
email: <a href=\"mailto:lieve.helsen@kuleuven.be\">lieve.helsen@kuleuven.be</a><br/>
</p>
</html>"));
end Contact;

class License "License"
  extends Modelica.Icons.Information;
  annotation (Documentation(info="<html>

<h4>License</h4>
<p>
Modelica IDEAS Library. Copyright (c) 1998-2025
Modelica Association,
KU Leuven, 3E and contributors.
All rights reserved.
</p>
<p>
Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:
</p>
<ol>
<li>
Redistributions of source code must retain the above copyright notice,
this list of conditions and the following disclaimer.
</li>
<li>
Redistributions in binary form must reproduce the above copyright notice,
this list of conditions and the following disclaimer in the documentation and/or
other materials provided with the distribution.
</li>
<li>
Neither the name of the copyright holder nor the names of its contributors may be used
to endorse or promote products derived from this software
without specific prior written permission.
</li>
</ol>
<p>
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS \"AS IS\"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO,
THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.
IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE,
EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
</p>
<p>
You are under no obligation whatsoever to provide any bug fixes, patches,
or upgrades to the features, functionality or performance of the source code
(\"Enhancements\") to anyone; however, if you choose to make your Enhancements
available either publicly, or directly to its copyright holders,
without imposing a separate written license agreement for such
Enhancements, then you hereby grant the following license: a non-exclusive,
royalty-free perpetual license to install, use, modify, prepare derivative
works, incorporate into other computer software, distribute, and sublicense
such enhancements or derivative works thereof, in binary and source code form.
</p>
<p>
Note: The license is a revised 3 clause BSD license with an ADDED paragraph
at the end that makes it easy to accept improvements.
</p>
<p>
<i>This is a copy of the license in <a href=\"https://github.com/open-ideas/IDEAS/blob/master/IDEAS/legal.html\">IDEAS/legal.html</a>.</i>
</p>

</html>"));
end License;

class References "References"
  extends Modelica.Icons.References;

  annotation (Documentation(info="<html>
<h4>Citing IDEAS</h4>
<p>
Please cite IDEAS using the reference provided below.
</p>
<p>
F. Jorissen, G. Reynders, R. Baetens, D. Picard, D. Saelens, and L. Helsen,
\"<a href=\"https://doi.org/10.1080/19401493.2018.1428361\">Implementation and verification of the IDEAS building energy simulation library</a>\",
<i>Journal of Building Performance Simulation</i>, vol. 11, no. 6, pp. 669&ndash;688, 2018.
</p>
<p>
<b>BibTeX entry</b>
<p style=\"margin-left: 30px;\">
@article{Jorissen2018ideas,<br/>
author = {Jorissen, Filip and Reynders, Glenn and Baetens, Ruben and Picard, Damien and Saelens, Dirk and Helsen, Lieve},<br/>
journal = {Journal of Building Performance Simulation},<br/>
title = {{Implementation and Verification of the IDEAS Building Energy Simulation Library}},<br/>
volume = {11},<br/>
issue = {6},<br/>
pages = {669-688},<br/>
doi={10.1080/19401493.2018.1428361},<br/>
year = {2018}<br/>
}
</p>

<h4>References on the development of IDEAS</h4>
<ul>
<li>
K. De Jonge, F. Jorissen, L. Helsen, and J. Laverge,
\"<a href=\"https://doi.org/10.26868/25222708.2021.30165\">Wind-Driven Air Flow Modelling in Modelica: Validation and Implementation in the IDEAS Library.</a>\",
<i>In Proceedings of Buildings Simulation 2021: 17th Conference of IBPSA</i>, Bruges, Belgium, pp. 1099&ndash;1106, 2021.
</li>
<li>
F. Jorissen, and L. Helsen,
\"<a href=\"https://doi.org/10.3384/ecp19157139 \">Integrated Modelica Model and Model Predictive Control of a Terraced House Using IDEAS</a>\",
<i>In Proceedings of the 13th International Modelica Conference</i>, Regensburg, Germany, 157:14, pp.10, 2019.
</li>
<li>
F. Jorissen, G. Reynders, R. Baetens, D. Picard, D. Saelens, and L. Helsen,
\"<a href=\"https://doi.org/10.1080/19401493.2018.1428361\">Implementation and verification of the IDEAS building energy simulation library</a>\",
<i>Journal of Building Performance Simulation</i>, vol. 11, no. 6, pp. 669&ndash;688, 2018.
</li>
<li>
F. Jorissen, M. Wetter, and L. Helsen,
\"<a href=\"https://doi.org/10.1080/19401493.2017.1421263\">Simplifications for hydronic system models in Modelica</a>\",
<i>Journal of Building Performance Simulation</i>, vol. 11, no. 6, pp. 639&ndash;654, 2018.
</li>
<li>
F. Jorissen, \"Toolchain for Optimal Control and Design of Energy Systems in Buildings\", <i>PhD thesis</i>, KU Leuven, Belgium, 2018.
</li>
<li>
B. van der Heijde, M. Fuchs,  C. Ribas Tugores, G. Schweiger, K. Sartor, D. Basciotti, D. Müller, C. Nytsch-Geusen, M. Wetter, and L. Helsen,
\"<a href=\"https://doi.org/10.1016/j.enconman.2017.08.072\">Dynamic equation-based thermo-hydraulic pipe model for district heating and cooling systems</a>\",
<i>Energy Conversion and Management</i>, vol. 151, pp. 158&ndash;169; 2017.
</li>
<li>
F. Jorissen, W. Boydens, and L. Helsen,
\"<a href=\"https://doi.org/10.1080/19401493.2016.1273391\">Validated air handling unit model using indirect evaporative cooling</a>\",
<i>Journal of Building Performance Simulation</i>, vol. 11, no. 1, pp. 48&ndash;64, 2017.
</li>
<li>
R. Baetens, R. De Coninck, F. Jorissen, D. Picard, L. Helsen, and D. Saelens,
\"<a href=\"https://doi.org/10.26868/25222708.2015.2243\">OpenIDEAS - An Open Framework for Integrated District Energy Simulations</a>\",
<i>In Proceedings of Building Simulation 2015: 14th Conference of IBPSA</i>, Hyderabad, India, pp. 347&ndash;354, 2015.
</li>
<li>
M. Wetter, M. Fuchs, P. Grozman, L. Helsen, F. Jorissen, M. Lauster, M. Dirk, C. Nytsch-Geusen, D. Picard, P. Sahlin, and M. Thorade,
\"<a href=\"https://doi.org/10.26868/25222708.2015.2414\">IEA EBC Annex 60 Modelica Library &ndash; An International Collaboration to Develop a Free Open-Source Model Library for Buildings and Community Energy Systems</a>\",
<i>In Proceedings of Building Simulation 2015: 14th Conference of IBPSA</i>, Hyderabad, India, pp. 395&ndash;402, 2015.
</li>
<li>
F. Jorissen, L. Helsen, and M. Wetter,
\"<a href=\"https://doi.org/10.3384/ecp1511859\">Simulation Speed Analysis and Improvements of Modelica Models for Building Energy Simulation</a>\",
<i>In Proceedings of the 11th International Modelica Conference</i>, Paris France, 118:6, pp. 59&ndash;69, 2015.
</li>
<li>
D. Picard, F. Jorissen, and L. Helsen,
\"<a href=\"https://doi.org/10.3384/ecp1511851\">Methodology for Obtaining Linear State Space Building Energy Simulation Models</a>\",
<i>In Proceedings of the 11th International Modelica Conference</i>, Paris France, 118:5, pp. 51&ndash;58, 2015.
</li>
<li>
D. Picard, and L. Helsen,
\"<a href=\"https://doi.org/10.3384/ecp14096857\">Advanced Hybrid Model for Borefield Heat Exchanger Performance Evaluation, an Implementation in Modelica</a>\",
<i>In Proceedings of the 10th International Modelica Conference</i>, Lund, Sweden, 96:89, pp. 857&ndash;866, 2014.
</li>
<li>
D. Picard, and L. Helsen,
\"A New Hybrid Model For Borefield Heat Exchangers Performance Evaluation\",
<i>In Proceedings of the ASHRAE Annual Conference</i>, vol. 120, no. 2, Seattle, United States, 2014.
</li>
</ul>
</html>"));
end References;

package ReleaseNotes "Release notes"
  extends Modelica.Icons.ReleaseNotes;

class Version_x "Version_x"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
<i>Notes for the next release.</i>
</p>
<h4>Highlights</h4>
<ul>
<li>
<i>To be completed just before the new release.</i>
</li>
</ul>

<h4>Backward-incompatible changes</h4>
<ul>
<li>
The models <code>IDEAS.Examples.Tutorial.DetailedHouse.DetailedHouse1</code> to
<code>DetailedHouse9</code> have been renamed to <code>DetailedHouse01</code> to
<code>DetailedHouse09</code>, so that they are listed in the order of the tutorial.
For Dymola, the conversion script updates models that use them.<br/>
This is for <a href=\"https://github.com/open-ideas/IDEAS/issues/1512\">#1512</a>.
</li>
</ul>

<h4>Detailed release notes</h4>
</html>"));
end Version_x;

class Version_4_0_0 "Version_4_0_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
IDEAS v4.0.0 has been released on August 20, 2025.
</p>
<h4>Highlights</h4>
<ul>
<li>
A new IDEAS logo has been developed and added to the README and Modelica package.
</li>
<li>
The <code>IDEAS.Buildings.Data</code> package has been revised, 
and a new library of building envelope constructions with different insulation levels has been added.
This package allows the selection of building constructions (Constructions, Frames, Glazing, Insulation, Materials) 
based on their classification in the EPC framework.
</li>
<li>
Significant improvements to the <code>IDEAS.Examples.Tutorial.DetailedHouse</code> tutorial.
</li>
<li>
A two-port interzonal airflow model has been developed, allowing to model the stack effect in buildings.
</li>
<li>
The DHW tap model has been significantly improved (<code>IDEAS.Fluid.Taps</code>).
</li>
<li>
A dynamic Photovoltaic-Thermal (PVT) model has been added (<code>IDEAS.Fluid.PVT</code>), 
including an extensive documentation and validation.
</li>
</ul>

<h4>Detailed release notes</h4>
<ul>
<li>
Merged latest version of IBPSA library has been merged (commit b6cff3bfe523804f88615c885326b244ba2d923a).
</li>
<li>
Added a dynamic Photovoltaic-Thermal (PVT) collector model (<code>IDEAS.Fluid.PVT</code>), 
including an extensive documentation and validation.
</li>
<li>
Revised and corrected the embedded pipe model.
</li>
<li>
Added a redesigned IDEAS logo to the README and Modelica package.
</li>
<li>
Updated the wind speed modifier calculation according to ASHRAE2005 and changed the 
default local terrain type to <code>Unshielded</code> in 
<code>IDEAS.BoundaryConditions.Interfaces.PartialSimInfoManager</code>.
</li>
<li>
Cleaned up and extended the IDEAS User's Guide.
</li>
<li>
Updated some models of <code>IDEAS.Buildings.Components</code> to avoid scripting errors in OpenModelica.
</li>
<li>
Updated <code>IDEAS.Examples.IBPSA.SingleZoneResidentialHydronicHeatPump</code> to fix the compatibility with OpenModelica.
</li>
<li>
Corrected errors in <code>IDEAS.Buildings.Data.Constructions.FloorOnGround</code>. 
Due to this change, the <code>locGain</code> parameter of <code>conTypFlo</code> 
in <code>IDEAS.Examples.IBPSA.SingleZoneResidentialHydronicHeatPump</code> had to be redeclared.
</li>
<li>
Added <code>OuterWall</code> as a possible construction type for a floor.
</li>
<li>
Cleaned up the repository by removing unused scripts, files, and images, 
and replacing equation images with inline equations.
</li>
<li>
Improved the graphical representation of <code>IDEAS.Examples.DetailedResidentialNoHeating</code> 
in the Diagram view of Dymola.
</li>
<li>
Added missing <code>m_flow</code> connections in <code>IDEAS.Buildings.Components.Shading.Box</code>.
</li>
<li>
Updated the existing IDEAS building constructions (<code>IDEAS.Buildings.Data.Constructions</code>) 
and added new building envelope data packages (Constructions, Frames, Glazing, Insulation, Materials).
This package allows the selection of building constructions based on their classification in the EPC framework.
</li>
<li>
Removed import \"package\" statements from some models and explicitly replaced it by <code>Modelica.package</code>, 
e.g. <code>Modelica.Units.SI</code>.
</li>
<li>
Updated models to avoid translation warnings when using <code>IDEAS.Buildings.Components.Examples.CavityInternalWall</code>.
</li>
<li>
Moved the existing tutorial to <code>IDEAS.Examples.Tutorial.DetailedHouse</code> 
and thoroughly revised its content.
</li>
<li>
Corrected ventilation mass flow rate calculation and updated nominal pressure drop
in <code>IDEAS.Templates.Ventilation.ConstantAirFlowRecup</code>.
</li>
<li>
Updated <code>Medium</code> package implementation in <code>IDEAS.Buildings.Components.Interfaces.PartialZone</code>
to avoid errors with <code>IDEAS.Buildings.Components.RectangularZoneTemplate</code>.
</li>
<li>
Changed unit of parameter <code>dT_nominal</code> to <code>Modelica.Units.SI.TemperatureDifference</code>
in <code>IDEAS.Fluid.Actuators.Valves.Simplified.Thermostatic3WayValve</code>.
</li>
<li>
Updated calculation of transmission design losses in the <code>IDEAS.Buildings.Components</code> models 
to allow custom indoor design temperatures.
</li>
<li>
Removed invalid <code>Shading</code> for <code>IDEAS.Buildings.Components.Shading.Interfaces.ShadingType</code>.
</li>
<li>
Replaced non-linear limiter block in screen models (<code>IDEAS.Buildings.Components.Shading</code>) 
by a proper control signal implementation and assert.
</li>
<li>
Updated scripts and BuildingsPy for merging IBPSA into IDEAS.
</li>
<li>
Updated view factor asserts in 
<code>IDEAS.Buildings.Components.BaseClasses.RadiativeHeatTransfer.ZoneLwDistribution</code> 
to guard against non-physical geometries.
</li>
<li>
Added <code>T_start_ground</code> parameter to the <code>IDEAS.Buildings.Components.SlabOnGround</code> model.
</li>
<li>
Revised the DHW tap model (<code>IDEAS.Fluid.Taps</code>).
</li>
<li>
Fixed wrong construction type and zone height for <code>IDEAS.Examples.PPD12.Structure</code>.
</li>
<li>
Removed duplicate parameter declarations in <code>IDEAS.Buildings.Components.Interfaces.PartialZone</code>
and <code>IDEAS.Fluid.Actuators.Valves.Simplified.ThreeWayValveMotor</code>.
</li>
<li>
Fixed bug in <code>IDEAS.Templates.Heating.BaseClasses.HysteresisHeating</code>.
</li>
<li>
Updated the CI runner used for unit tests.
</li>
<li>
Created a BOPTEST branch which is up-to-date with the master branch except for the expandable connectors (see change below)
as OpenModelica does not yet support expandable connectors.
</li>
<li>
Change <code>IDEAS.Buildings.Components.Interfaces</code> connectors to expandable
to avoid errors in Wolfram System Modeler and to improve compatibility with the Modelica language specification.
</li>
<li>
Added a file containing the Belpex spot price for 2021.
</li>
<li>
Added a weather file containing data measured at the Vliet building (Heverlee, Belgium) in 2021.
</li> 
<li>
Added a two-port interzonal airflow implementation to model stack-effect. 
On top of this, an assert was added to do a first check of the floor heights as provided by the user.
</li>
<li>
Added cavity support for ceilings and floors.
</li>
<li>
Modelled air layer between screen and window that heats up.
</li>
<li>
Updated several models to be compatible with OpenModelica.
</li> 
<li>
Updated U-value of window frames (<code>IDEAS.Buildings.Data.Frames</code>) and added references.
</li>
<li>
Updated material properties (<code>IDEAS.Buildings.Data</code>) and added references.
</li>
<li>
Fixed illegal connections for Modelon Impact in
<code>IDEAS.Examples.TwinHouses.BaseClasses.Structures.TwinhouseN2</code>.
</li>
</ul>
</html>"));
end Version_4_0_0;

class Version_3_0_0 "Version_3_0_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
IDEAS 3.0.0 was released on May 3, 2022. It includes:
</p>
<ul>
<li>
A conversion of IDEAS v2.2.2 to MSL 4.0.0.
</li>
<li>
An update of IBPSA models to commit f36e99e064c162dc9772137e7d9990f52b6f59c9.
</li>
<li>
Support for Dymola 2022x.</li>
<li>
An update of the default weather file (see <a href=\"https://github.com/open-ideas/IDEAS/issues/1239\">#1239</a>).
</li>
<li>
An update of the README.md on the front page of GitHub.
</li>
</ul>
</html>"));
end Version_3_0_0;

class Version_2_2_2 "Version_2_2_2"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
IDEAS 2.2.2 was released on April 2, 2022.
</p>
<p>
It is the final release that supports the Modelica Standard v3.3 and MSL v3 before updating to MSL 4.0.0.
Only a few changes were performed. Most importantly, some compatibility fixes for OpenModelica were added.
</p>
</html>"));
end Version_2_2_2;

class Version_2_2_1 "Version_2_2_1"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
IDEAS 2.2.1 was released on September 20, 2021.
</p>
<p>
This update includes an IBPSA merge up to commit f15e041c818bfc38b5b32aa8ad8e3e119ffc92de, 
which fixes crashes when using the weather data reader with the Brussels.mos weather file in recent versions of Dymola.
</p>
</html>"));
end Version_2_2_1;

class Version_2_2_0 "Version_2_2_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
IDEAS 2.2.0 was released on June 9, 2021. The most notable changes are:
</p>
<ul>
<li>
Interzonal airflow support has been added. See the SimInfoManager documentation for more details.
</li>
<li>
IBPSA has been updated to commit 443cb50b7ce58ac1585688
</li>
<li>
Emulator models have been added for the IBPSA project 1 WP 1.2 BOPTEST.
</li>
<li>
A tutorial has been added in IDEAS.Examples.Tutorial
</li>
<li>
Unit test results have been updated to Dymola 2020.
</li>
<li>
The default n50 value has been increased from 0.4 to 3 ACH.
</li>
<li>
The default IDEAS weather file has been changed since the old file data was shifted by one hour. The new file source is IWEC.
</li>
</ul>
<p>
Detailed release notes:
</p>
<ul>
<li>
An implementation has been added for a VAV model that has additional parameters for indicating the minimum and maximum VAV flow rate.
</li>
<li>
An implementation has been added for a shading controller that considers the solar irradiation on an inclined surface instead of on a horizontal surface.
</li>
<li>
An implementation has been added for a simple clock.
</li>
<li>
The number of default glazing system options has been reduced.
</li>
<li>
The zone Medium now equals IDEAS.Media.Air by default.
</li>
<li>
The implementation of ExteriorSolarAbsorption has been revised such that no initial equation is needed.
</li>
<li>
The orientation detection functionality has been improved for horizontal surfaces.
</li>
<li>
The heat of evaporation of water has been changed to a more accurate value in the internal gains model.
</li>
<li>
The thermostatic radiator valve implementation has been revised to avoid numerical problems.
</li>
<li>
Errors and warnings in various models have been improved.
</li>
<li>
The specific heat capacity of DryAir was wrong. This has been fixed.
</li>
<li>
The EmbeddedPipe model has been improved.
</li>
<li>
BESTEST results have been updated.
</li>
<li>
The glazing and frame thermal mass has been split for numerical reasons.
</li>
<li>
The external convection implementation of surfaces has been revised.
</li>
<li>
An 'inverse Perez model' has been added, which computes global and diffuse solar irradiation from 3 distinct measurements on an inclined surface.
</li>
<li>
The zone icon now displays the number of connected surfaces.
</li>
<li>
Inclination and/or azimuth angles can now be indicated using bullets (for S/E/N/W, etc) instead of manually filling in the exact value.
</li>
<li>
Fixed a division by zero in ThreeWayValveMotor.
</li>
<li>
Fixed a bug in the indirect evaporative heat exchanger that caused it to fail for balanced flow rates.
</li>
<li>
A tool has been added for validating a window U value according to EN673, see IDEAS/Buildings/Components/Validations/WindowEN673.mo.
</li>
<li>
A new boundary model has been added that internally sets the exterior air boundary conditions: OutsideAir.
</li>
<li>
Cleaned up old glazing records.
</li>
<li>
Users are now warned about missing coatings in glazing systems. The warning can be disabled.
</li>
<li>
Fixed an issue where dp_nominal=0 caused a division by zero in the EmbeddedPipe.
</li>
<li>
Fixed an issue where the TSensor output of the zone was on top of the ppm output.
</li>
<li>
Fixed OpenModelica import errors.
</li>
<li>
Revised the mixing implementation of ThreeWayValveMotor.
</li>
<li>
Propagated mSenFac in ThreeWayValveMotor.
</li>
<li>
Updates to PPD12 model.
</li>
<li>
 Re-enabled pressure drop by default in EmbeddedPipe.
</li>
<li>
A reasonable default humidity has been added for the Fanger comfort model when dry air is used.
</li>
<li>
A bug has been fixed in the BuildingShade model that caused negative shading fractions.
</li>
<li>
Added an assert that verifies the correct flow direction of the EmbeddedPipe.
</li>
<li>
A sensible initial state, different from 0, for the CO2 concentration has been added for zones.
</li>
<li>
An option has been added for scaling the number of occupants input of a zone by the zone surface area.
</li>
<li>
The lateral displacement of horizontal fins can now be controlled instead of controlling the horizontal fin angle.
</li>
<li>
An inconsistency in the computation of CO2 concentrations has been fixed.
</li>
<li>
The impact of horizontal fin shading on the diffuse solar irradiation is modelled in more detail.
</li>
</ul>
<p>
Acknowledgements:
</p>
<ul>
<li>
We thank Ian Beausoleil-Morrison for his contribution to the exterior surface convection modelling.
</li>
<li>
We thank Klaas De Jonge for his contribution to the interzonal air flow implementation modelling.
</li>
<li>
We thank all participants of IBPSA project 1 and Michael Wetter in particular for their contributions to the IBPSA library.
</li>
<li>
We thank VLAIO (HBC 2018.2092), the EU (grant number 723649 - MPC-; GT) and KU Leuven (project C32/18/063) for their financial support, which made this development possible.
</li>
</ul>
</html>"));
end Version_2_2_0;

class Version_2_1_0 "Version_2_1_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
IDEAS 2.1.0 was released on February 28, 2019. The most important changes are:
</p>
<ul>
<li>
IBPSA has been updated up to commit 2d6a5a6ff80.
</li>
<li>
The twin house example model has been re-added to the library.
</li>
<li>
The PPD12 example now includes a model that compares a rule-based controller with a model predictive controller.
</li>
</ul>
<p>
Detailed release notes:
</p>
<ul>
<li>
Deprecated IDEAS.Fluid.Actuators.Valves.Simplified.ThreeWayValve.
</li>
<li>
Extended IDEAS.Buildings.Components.Shading.BuildingShade with a parameter for configuring partial shading.
</li>
<li>
Added a two-way and three-way valve with a mixed linear-equal percentage opening characteristic.
</li>
<li>
Added a bypass for the PPD12 air handling unit.
</li>
<li>
Modified the way how initial equations are defined for wall models. This avoids duplicate initial equations.
</li>
<li>
Fixed a bug in the zone model when allowFlowReversal was set to false.
</li>
<li>
Added an option to set a fixed boundary condition temperature in BoundaryWall.
</li>
<li>
Added a utility that automatically checks the git version of library dependencies when running a model, for enhanced version checking of models.
</li>
<li>
Revised the implementation of the thermostatic radiator valve model such that it is smooth.
</li>
<li>
Revised documentation in ExteriorSolarAbsorption.
</li>
<li>
Fixed a compatibility bug with OpenModelica.
</li>
<li>
Removed reference to non-existent parameter in RectangularZoneTemplate.
</li>
</ul>
</html>"));
end Version_2_1_0;

class Version_2_0_0 "Version_2_0_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
IDEAS 2.0.0 was released on September 28, 2018. Highlights of this release compared to v1.0.0 are:
</p>
<ul>
<li>
Unit tests have been automated. 
When a developer makes a pull request against the master, unit tests are run automatically using Travis CI. 
This greatly simplifies the development process when no unit test results change.
</li>
<li>
IDEAS has been updated to IBPSA version 3.0. This includes a new heat pump model and a thoroughly updated borefield model.
</li>
<li>
Some old models have been removed, and the library has been cleaned up in general.
</li>
<li>
New example models and unit tests have been added that better demonstrate how IDEAS can be used. In general, the documentation of the library has improved.
</li>
<li>
The OuterWall model now natively supports shading from external buildings using the BuildingShade model.
</li>
<li>
The InternalWall model now has the option to simulate natural convection through open doors or cavities.
</li>
<li>
The license has been modified from MSL2 to BSD3.
</li>
<li>
LIDEAS has been merged into IDEAS. LIDEAS contains code for linearising an IDEAS building envelope model and for exporting it as a state space model. 
For more details, see http://www.ep.liu.se/ecp/118/005/ecp1511851.pdf
</li>
</ul>
<p>
Detailed release notes:
</p>
<ul>
<li>
The RectangularZoneTemplate has been extended considerably. Some changes are not reverse compatible.<br/>
Internal walls can no longer be combined with a window.<br/>
A building shade option has been added for outer walls.<br/>
An option has been added to completely drop one of the surfaces of the model.<br/>
An option has been added to override the default wall lengths.<br/>
An option to add a wall entirely enclosed by the zone has been added.<br/>
The Window model has been made replaceable such that a fully configured window can easily be used.<br/>
An option for adding a cavity to internal walls has been added.<br/>
An option to add a cavity to internal walls has been added.<br/>
An option has been added to include an internal wall that is completely surrounded by the zone.<br/>
External proBus connectors are now vectors.
</li>
<li>
The EmbeddedPipe model has been modified:<br/>
The parameter useSimplifiedRt has been removed.<br/>
The implementation now has final alpha=0 in the PrescribedHeatFlowRate blocks, which can significantly reduce the size of algebraic loops that are formed.
</li>
<li>
A bug has been solved in the BuildingShade model that caused it to only work correctly for south-oriented surfaces.
</li>
<li>
A bug has been solved in the computation of the absolute humidity. 
The shading models now compute the impact on the diffuse solar irradiation more accurately. 
Although the used models are relatively simple, they are more accurate than the previous implementation, which disregarded the influence completely.
</li>
<li>
Several bugs have been solved in the implementation of the Adsolair internal controller, which caused the unit not to work as intended.
</li>
<li>
A bug has been fixed where the Zone model did not work when the air medium did not contain water vapour.
</li>
<li>
The zone model now has several options for defining the occupancy internally. 
A fixed occupancy, a table, or an external input can be used. 
The relevant block is replaceable such that users can write their own occupancy models.
</li>
<li>
Fixed the propagation of T_start in MonoLayerDynamic.
</li>
<li>
A bug has been fixed where the shading control input of the window model was not displayed correctly.
</li>
<li>
Two new shading models have been added: a horizontal fin shading model and the combination of a horizontal fin shading model with an overhang.
</li>
<li>
ThreeWayValveMotor now also has a valve leakage since the old implementation can lead to singularities when the flow rate is exactly zero.
</li>
<li>
The azimuth angle computation has been modified such that the argument of an arcsin cannot become larger than 1 due to roundoff/numerical errors. 
This caused models to crash in very rare occasions.
</li>
<li>
Atmospheric pressure and relative humidity have been added to the weather bus since these variables are sometimes used to set the boundary conditions of a zone using a Boundary_pT.
</li>
<li>
Fixed a bug in RunningMeanTemperatureEN15251 where the model output is incorrect for non-zero start times.
</li>
<li>
A bug was fixed to correctly propagate the parameters energyDynamicsAir and mSenFac into the zone air model.
</li>
<li>
The StrobeInfoManager has been modified such that it also works for negative simulation times.
</li>
<li>
A dry air medium for MPC applications has been added.
</li>
<li>
The unit test tolerances have been decrease from the default of 1e-4 to 1e-6 to achieve more consistent results in the automated unit tests. 
LSodar is now used instead of DASSL.
</li>
<li>
The zone air states now have a nominal attribute such that the state variables are better scaled when using implicit integrators. 
Similarly, the nominal values of the FluidPorts have been set.
</li>
<li>
OuterWall can now be used as a floor.
</li>
<li>
A bug has been corrected in the BESTEST weather file.
</li>
<li>
Many old models have been removed and examples that depend on them have been updated to better illustrate how IDEAS can/should be used.
</li>
<li>
The OuterWall model now also supports the computation of shading cast by external objects buildings. 
Future work should extend the set of supported shading models.
</li>
<li>
The SimInfoManager now exposes the same WeatherBus of the one used in the LBL Buildings library. 
The Buildings library solar thermal collectors are thus natively supported.
</li>
<li>
IDEAS is now licensed under BSD3.
</li>
<li>
Added multiple asserts that avoid the improper use of IDEAS models.
</li>
<li>
Added an output for the CO2 concentration in the Zone model, which outputs zero when the Zone Medium does not contain CO2.
</li>
<li>
The window model has been extended such that it can be configured to consist of nWin identical windows. 
This makes it easier to correctly configure the shading of multiple identical windows. 
The heat flow rates are simply scaled by nWin.
</li>
<li>
IDEAS 2.0 is based on IBPSA 3.0, which includes general performance and documentation improvements. Notable additions from the IBPSA library are:<br/>
A heat pump model that implements a detailed thermodynamic cycle has been added.<br/>
A thermal storage tank model has been added.<br/>
A geothermal bore field model has been added.<br/>
A model has been added for directly writing .csv result files. These result files can also be used as an input for a CombiTimeTable.
</li>
<li>
IDEAS now supports multiple trace substances for the zone model, i.e. other trace substances than CO2 are also supported.
</li>
<li>
The Zone models now have the option for computing thermal heat gains due to lighting. 
Various zone types are supported, which determine the illuminance requirements. 
The lighting type determines the electrical power required for this illuminance. 
A lighting controller determines whether the lighting is enabled. 
</li>
</ul>
</html>"));
end Version_2_0_0;

class Version_1_0_0 "Version_1_0_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
Major changes compared to v0.3.0 are:
</p>
<ul>
<li>
IDEAS 1.0.0 is based on Annex 60 version 1.0.
</li>
<li>
The IDEAS packages have been restructured to be more in line with the Annex 60 package structure.<br/>
IDEAS.Constants has been replaced by IDEAS.Types<br/>
The SimInfoManager has been moved to IDEAS.BoundaryConditions<br/>
Interfaces such as HeatingSystem and BaseCircuits have been moved to IDEAS.Templates 
</li>
<li>
Setting up new Construction records has been simplified. Parameter values nLay and nGain are now inferred from other parameters.
</li>
<li>
Added optional parameter incLastLay to Construction records. Users may use this to double-check if InternalWalls are connected as intended.
</li>
<li>
Changed possible connections of internal gains to surfaces.
</li>
<li>
Improved convection and thermal radiation equations for accuracy and computational speed.
</li>
<li>
Added an option to the zone model for evaluating thermal comfort.
</li>
<li>
Added an option to the zone model for computing the sensible and latent heat gains from occupants.
</li>
<li>
The zone air model is now replaceable such that custom models may be created.
</li>
<li>
Added a zone template that allows adding a rectangular zone, including four walls, four optional windows, a floor, and a ceiling.
</li>
<li>
Renamed some variables. A conversion script is provided to update user models.<br/>
TStar has been renamed to TRad in the zone model.<br/>
flowPort_Out and flowPort_In have been renamed in the zone model, heating system, ventilation system and structure models.<br/>
Some Annex 60 models were renamed.
</li>
<li>
Added example model of a terraced house in IDEAS.Examples.PPD12
</li>
<li>
Added twin house validation models in IDEAS.Examples.TwinHouse
</li>
<li>
Added solar irradiation model for window frames.
</li>
<li>
Added optional thermal bridge model for windows.
</li>
<li>
Extended implementation of building shade model.
</li>
<li>
Fixed bug in view factor implementation.
</li>
<li>
Updated documentation for many models in IDEAS.Buildings
</li>
<li>
Added thermostatic valve model: IDEAS.Fluid.Actuators.Valves.TwoWayTRV
</li>
<li>
Removed insulationType and insulationThickness parameters. These should now be defined in the Construction records.
</li>
<li>
Harmonised implementation of Perez solar irradiation model with Annex 60 implementation.
</li>
<li>
Cleaned up implementation of BESTEST models.
</li>
<li>
Added new, specialised window types.
</li>
<li>
Added options for model linearisation.
</li>
<li>
Improved accuracy of the model that computes internal longwave radiation.
</li>
<li>
Improved accuracy of the model that computes exterior sky temperature.
</li>
<li>
Moved the Electrical package into the Experimental package since this package contains broken models.
</li>
<li>
Added unit tests for templates.
</li>
<li>
Added Menerga Adsolair model.
</li>
</ul>
</html>"));
end Version_1_0_0;

class Version_0_3_0 "Version_0_3_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>Major changes compared to v0.2.0 are:</p>
<ul>
<li>
Added code for checking conservation of energy
</li>
<li>
Added options for linear/non-linear radiative heat exchange and convection for exterior and interior faces of walls and floors/ceilings. 
Respective correlations have been changed.
</li>
<li>
Improved overall efficiency and reduced warnings.
</li>
<li>
The emissivity of window coatings must now be specified as a property of the solid (glass sheet) and not as a property of the gas between the glass sheets. 
This is only relevant if you create your own glazing.
</li>
<li>
Merged Annex 60 library up to commit d7749e3
</li>
<li>
Expanded unit tests
</li>
<li>
Improved implementation of Koschenz's model for TABS and added an option to discretize TABS sections.
</li>
<li>
Added new building shade components.
</li>
<li>
Removed inefficient code that would lead to numerical Jacobians in the grid.
</li>
<li>
Added new AC and DC electrical models.
</li>
</ul>
</html>"));
end Version_0_3_0;

class Version_0_2_0 "Version_0_2_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>Major changes compared to v0.1.0 are:</p>
<ul>
<li>
The *.TMY3 file is used as the default climate file, and its reader is adopted from the LBNL Buildings library.
</li>
<li>
The IDEAS/Buildings/. package is updated so that the building components require only a single connector to be connected with the zone.
</li>
<li>
All hydronic components in IDEAS/Fluid are defined and updated based on the IEA EBC Annex60 models.
</li>
</ul>
</html>"));
end Version_0_2_0;

class Version_0_1_0 "Version_0_1_0"
  extends Modelica.Icons.ReleaseNotes;
  annotation (Documentation(info="<html>
<p>
This is the first version integrated in the IDEAS tool and made available to the public.
</p>
</html>"));
end Version_0_1_0;

annotation (Documentation(info="<html>
<p>
This section summarises the changes that have been performed
on the IDEAS library.
</p>
<ul>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_4_0_0\">Version 4.0.0</a> (August 20, 2025)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_3_0_0\">Version 3.0.0</a> (May 3, 2022)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_2_2_2\">Version 2.2.2</a> (April 2, 2022)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_2_2_1\">Version 2.2.1</a> (September 20, 2021)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_2_2_0\">Version 2.2.0</a> (June 9, 2021)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_2_1_0\">Version 2.1.0</a> (February 28, 2019)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_2_0_0\">Version 2.0.0</a> (September 28, 2018)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_1_0_0\">Version 1.0.0</a> (May 5, 2017)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_0_3_0\">Version 0.3.0</a> (October 28, 2015)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_0_2_0\">Version 0.2.0</a> (January 12, 2015)
</li>
<li>
<a href=\"modelica://IDEAS.UsersGuide.ReleaseNotes.Version_0_1_0\">Version 0.1.0</a> (December 11, 2011)
</li>
</ul>
</html>"));
end ReleaseNotes;

annotation (DocumentationClass=true, Documentation(info="<html>
<div align=\"center\">
<img height=\"100\" alt=\"IDEAS logo\" src=\"modelica://IDEAS/Resources/Images/IDEAS-logo-light.png\"/>
</div>
<p>
<span style=\"font-family: Courier New;\">IDEAS</span> is a Modelica library for 
<b>I</b>ntegrated <b>D</b>istrict <b>E</b>nergy <b>A</b>ssessment <b>S</b>imulations.
This free and open-source library enables simultaneous transient simulation of integrated thermal and electrical energy systems
including buildings at both individual (building) and collective (district) level. The IDEAS library extends from the
<a href=\"https://github.com/ibpsa/modelica-ibpsa\">Modelica IBPSA library</a> and has a particular focus on the development
of detailed building models. It is one of the four sister libraries that extend from the core Modelica IBPSA library, alongside
<a href=\"https://github.com/RWTH-EBC/AixLib\">AixLib</a>, <a href=\"https://github.com/lbl-srg/modelica-buildings\">Modelica Buildings</a>,
and <a href=\"https://github.com/UdK-VPT/BuildingSystems\">BuildingSystems</a>. IDEAS clearly differs from existing building energy system
simulation tools by integrating the dynamics of all hydronic, thermal, and electrical components at both the building and aggregated level within a single model and solver.</p>
<h4>Content</h4>
<p>
Main packages are listed below:
</p>
<ul>
<li>
<a href=\"modelica://IDEAS.Buildings\">Buildings</a> contains component models for modelling building envelopes.
</li>
<li>
<a href=\"modelica://IDEAS.Fluid\">Fluid</a> contains component models for modelling fluid systems.
</li>
<li>
<a href=\"modelica://IDEAS.Examples\">Examples</a> contains example models that demonstrate the use of
<a href=\"modelica://IDEAS.Buildings\">Buildings</a> and <a href=\"modelica://IDEAS.Fluid\">Fluid</a>.
</li>
</ul>
<p>
Package and model specific documentation can be found in the respective User&apos;s Guides and model documentation.
</p>
<h4>Feedback</h4>
<p>
IDEAS is developed at <a href=\"https://github.com/open-ideas/IDEAS\">GitHub</a>. 
Feel free to create an <a href=\"https://github.com/open-ideas/IDEAS/issues\">issue</a> in case you have a problem or a suggestion.
</p>
</html>", revisions="<html>
<ul>
<li>
July 30, 2025, by Lucas Verleyen:<br/>
Update for IDEAS v4.0.0.
</li>
<li>
January 12, 2017, by Filip Jorissen:<br/>
Updated for IDEAS 1.0
</li>
</ul>
</html>"));
end UsersGuide;
