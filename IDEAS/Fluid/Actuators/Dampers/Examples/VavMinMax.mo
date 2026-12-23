within IDEAS.Fluid.Actuators.Dampers.Examples;
model VavMinMax
  "Variable air volume damper with minimum and maximum mass flow rate fractions"
  extends Modelica.Icons.Example;
  package Medium = IDEAS.Media.Air "Medium model for air";

  Modelica.Blocks.Sources.Ramp yRam(
    duration=0.3,
    offset=0,
    startTime=0.2,
    height=1) "Control signal"
    annotation (Placement(transformation(extent={{-20,60},{0,80}})));

  IDEAS.Fluid.Sources.Boundary_pT sou(
    redeclare package Medium = Medium,
    p(displayUnit="Pa") = 101335,
    T=293.15,
    nPorts=2) "Pressure boundary condition"
    annotation (Placement(transformation(extent={{-60,-10},{-40,10}})));

  IDEAS.Fluid.Sources.Boundary_pT sin(
    redeclare package Medium = Medium,
    nPorts=2) "Pressure boundary condition"
    annotation (Placement(transformation(extent={{80,-10},{60,10}})));

  IDEAS.Fluid.Actuators.Dampers.PressureIndependent preInd(
    redeclare package Medium = Medium,
    m_flow_nominal=1,
    use_strokeTime=false,
    dpDamper_nominal=10,
    dpFixed_nominal=5)
    "Pressure independent damper, for comparison"
    annotation (Placement(transformation(extent={{0,20},{20,40}})));

  IDEAS.Fluid.Actuators.Dampers.Vav vav(
    redeclare package Medium = Medium,
    m_flow_nominal=1,
    use_strokeTime=false,
    dpDamper_nominal=10,
    dpFixed_nominal=5,
    fraMax=0.75,
    fraMin=0.3)
    "Variable air volume damper with mass flow rate between 0.3 and 0.75 times m_flow_nominal"
    annotation (Placement(transformation(extent={{0,-40},{20,-20}})));

equation
  connect(yRam.y, preInd.y)
    annotation (Line(points={{1,70},{10,70},{10,42}}, color={0,0,127}));
  connect(yRam.y, vav.y) annotation (Line(points={{1,70},{30,70},{30,-10},{10,
          -10},{10,-18}}, color={0,0,127}));
  connect(sou.ports[1], preInd.port_a) annotation (Line(points={{-40,-1},{-20,
          -1},{-20,30},{0,30}}, color={0,127,255}));
  connect(sou.ports[2], vav.port_a) annotation (Line(points={{-40,1},{-20,1},{
          -20,-30},{0,-30}}, color={0,127,255}));
  connect(preInd.port_b, sin.ports[1]) annotation (Line(points={{20,30},{40,30},
          {40,-1},{60,-1}}, color={0,127,255}));
  connect(vav.port_b, sin.ports[2]) annotation (Line(points={{20,-30},{40,-30},
          {40,1},{60,1}}, color={0,127,255}));
  annotation (experiment(Tolerance=1e-6, StopTime=1.0),
__Dymola_Commands(file="modelica://IDEAS/Resources/Scripts/Dymola/Fluid/Actuators/Dampers/Examples/VavMinMax.mos"
        "Simulate and plot"),
Documentation(info="<html>
<p>
Test model for the variable air volume damper
<a href=\"modelica://IDEAS.Fluid.Actuators.Dampers.Vav\">IDEAS.Fluid.Actuators.Dampers.Vav</a>.
The control signal is a ramp from <i>0</i> to <i>1</i>.
The mass flow rate of the VAV damper varies between
<code>fraMin*m_flow_nominal</code> and <code>fraMax*m_flow_nominal</code>,
while the mass flow rate of the pressure independent damper
<code>preInd</code> varies between <i>0</i> and <code>m_flow_nominal</code>.
</p>
</html>", revisions="<html>
<ul>
<li>
December 9, 2026, by Lucas Verleyen:<br/>
First implementation, based on the VAV damper that was added to
<a href=\"modelica://IDEAS.Fluid.Actuators.Dampers.Examples.Damper\">IDEAS.Fluid.Actuators.Dampers.Examples.Damper</a>
in April 2021 by Filip Jorissen.
Moved to a separate example so that the damper example follows IBPSA.
See <a href=\"https://github.com/open-ideas/IDEAS/issues/1514\">#1514</a>.
</li>
</ul>
</html>"));
end VavMinMax;
