within IDEAS.Buildings.Components.Examples;
model ZoneStatic "Zone with constant boundary conditions"
  extends Modelica.Icons.Example;
  package Medium = IDEAS.Media.Air;
  inner BoundaryConditions.SimInfoManager sim(computeConservationOfEnergy=true)
    annotation (Placement(transformation(extent={{-100,80},{-80,100}})));
  IDEAS.Buildings.Components.Zone zone(
    redeclare package Medium = Medium,
    allowFlowReversal=true,
    V=20,
    nSurf=2,
    n50=0.01,
    ignAss=true)
          "First zone"
    annotation (Placement(transformation(extent={{20,0},{40,20}})));
  IDEAS.Buildings.Components.Interfaces.DummyConnection dummyConnection(
    redeclare package Medium = Medium,
    A=15, T=Medium.T_default)
    annotation (Placement(transformation(extent={{-40,-20},{-20,0}})));
  IDEAS.Buildings.Components.Interfaces.DummyConnection dummyConnection1(
    redeclare package Medium = Medium,
    A=10, T=Medium.T_default,
    inc(k=IDEAS.Types.Tilt.Ceiling))
    annotation (Placement(transformation(extent={{-40,20},{-20,40}})));
  IDEAS.Fluid.Sources.MassFlowSource_T sou(
    redeclare package Medium = Medium,
    m_flow=0.1,
    nPorts=2)   "Mass flow source" annotation (Placement(transformation(
        extent={{-10,-10},{10,10}},
        rotation=270,
        origin={30,70})));
  Fluid.Sources.Boundary_pT sin(          redeclare package Medium = Medium,
      nPorts=2)
    "Mass flow sink"
    annotation (Placement(transformation(extent={{0,40},{20,60}})));
equation
  connect(zone.propsBus[1], dummyConnection.zoneBus) annotation (Line(
      points={{20,13.5},{12,13.5},{-20,13.5},{-20,-10.2}},
      color={255,204,51},
      thickness=0.5));
  connect(dummyConnection1.zoneBus, zone.propsBus[2]) annotation (Line(
      points={{-20,29.8},{-20,14.5},{20,14.5}},
      color={255,204,51},
      thickness=0.5));
  connect(zone.ports[1], sin.ports[1]) annotation (Line(points={{30,20},{30,46},
          {20,46},{20,49}},color={0,127,255}));
  connect(zone.ports[2], sou.ports[1])
    annotation (Line(points={{30,20},{29,20},{29,60}}, color={0,127,255}));
  annotation (Icon(coordinateSystem(preserveAspectRatio=false)), Diagram(
        coordinateSystem(preserveAspectRatio=false)),
    experiment(
      StopTime=10000,
      Tolerance=1e-06,
      __Dymola_Algorithm="Lsodar"),
    __Dymola_Commands(file="Resources/Scripts/Dymola/Buildings/Components/Examples/ZoneStatic.mos"
        "Simulate and plot"),
    Documentation(revisions="<html>
<ul>
<li>
December 30, 2026, by Martin Sj&ouml;lund:<br/>
Redeclared the medium of the dummy connections, because the default medium is partial.<br/>
This is for <a href=\"https://github.com/open-ideas/IDEAS/issues/1328\">#1328</a>.
</li>
<li>
April 26, 2024 by Jelger Jansen:<br/>
Set parameter <code>ignAss</code> to ignore view factor assert.
This is for <a href=\"https://github.com/open-ideas/IDEAS/issues/1272\">#1272</a>.
</li> 
</ul>
</html>"));
end ZoneStatic;
