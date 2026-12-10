within IDEAS.Experimental.Electric.Batteries;
package UsersGuide "User's Guide"
extends Modelica.Icons.Information;


class References "References"
  extends Modelica.Icons.References;

  annotation (Documentation(info="<html>
<table border=\"0\" cellspacing=\"0\" cellpadding=\"2\" summary=\"references\">
    <tr>
      <td valign=\"top\">[Ahl10]</td>
      <td valign=\"top\">K.-H. Ahlert,
        &quot;Economics of Distributed Storage Systems: An economical analysis of arbitrage-maximizing storage systems at the end consumer lever,&quot;
        PhD thesis, Karlsuher Institut fur Technologie, Germany, 2010
        vol. 55, no. 1, pp. 407-416, Jan. 2008.</td>
    </tr>
    <tr>
      <td valign=\"top\">[Geth10]</td>
      <td valign=\"top\">F. Geth, J. Tant, E. Haesen, J. Driesen, R. Belmans,
        &quot;Integration of Energy Storage in Distribution Grids,&quot;
        <i>IEEE Power and Energy Society General Meeting</i>,
        2010.</td>
    </tr>
</table>

</html>"));
end References;

class RevisionHistory "Revision History"
  extends Modelica.Icons.ReleaseNotes;

  annotation (Documentation(info="<html>
</html>", revisions="<html>
<table border=\"1\" cellspacing=\"0\" cellpadding=\"2\" summary=\"revision history\">
    <tr>
      <th>Version</th>
      <th>Revision</th>
      <th>Date</th>
      <th>Author</th>
      <th>Comment</th>
      </tr>
      <tr>
      <td valign=\"top\">2.0.0</td>
      <td valign=\"top\">/</td>
      <td valign=\"top\">2015-04-09</td>
      <td valign=\"top\">J. Van Roy</td>
      <td valign=\"top\">Implementation changes</td>
    </tr>
    <tr>
      <td valign=\"top\">1.0.0</td>
      <td valign=\"top\">/</td>
      <td valign=\"top\">2012-04-19</td>
      <td valign=\"top\">J. Van Roy</td>
      <td valign=\"top\">First public version</td>
    </tr>
</table>
</html>"));
end RevisionHistory;

annotation (DocumentationClass=true, Documentation(info="<html>
<p>
The Battery Package implements everything that 
has to do with a battery system itself.
</p>
<p>
The possibility exist to charge and discharge the batteries 
according to a certain strategy (to define) 
<a href=\"modelica://IDEAS.Electric.Battery.BatterySystemGeneral\">BatterySystemGeneral</a>.
</p>
<p>
The battery is modeled on system level. 
The SoC (State of Charge) of the battery is calculated with the energy flows. 
The models are:
</p>
<ol>
<li>Battery: Calculation of SoC.</li>
<li>BatteryCtrlGeneral: Depending on the current SoC of the battery system, it may be required to limit the power exchange.</li>
<li>BatterySystemGeneral: Total battery system with connection possibilities to the grid.</li>
</ol>
<p>
The following battery parameters are included:
</p>
<ol>
<li>Inverter efficienties: charging and discharging (grid <-> inverter)</li>
<li>Battery efficiencies: charging and discharging (invertor <-> battery)</li>
<li>Self-discharge: %/month</li>
<li>Ratio of maximum (dis)charging powers vs. nominal battery capacity</li>
</ol>
</html>"));
end UsersGuide;
