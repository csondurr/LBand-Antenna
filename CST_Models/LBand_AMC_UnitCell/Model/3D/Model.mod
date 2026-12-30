'# MWS Version: Version 2025.0 - Aug 30 2024 - ACIS 34.0.1 -

'# length = mm
'# frequency = GHz
'# time = ns
'# frequency range: fmin = 1.2 fmax = 2.0
'# created = '[VERSION]2025.0|34.0.1|20240830[/VERSION]


'@ define units

'[VERSION]2025.0|34.0.1|20240830[/VERSION]
With Units
  .SetUnit "Frequency", "GHz"
  .SetUnit "Length", "mm"
  .SetUnit "Time", "ns"
End With

'@ cst_mcp_2

'[VERSION]2025.0|34.0.1|20240830[/VERSION]
With Material
  .Reset
  .Name "FR4_Lossy"
  .Type "Normal"
  .Colour "0.3", "0.6", "0.2"
  .Transparency "0"
  .Epsilon "4.35"
  .Mu "1"
  .Sigma "0"
  .TanD "0.022"
  .TanDFreq "0"
  .TanDGiven "True"
  .TanDModel "ConstTanD"
  .TanDM "0"
  .TanDMFreq "0"
  .TanDMGiven "False"
  .Create
End With

'@ cst_mcp_3

'[VERSION]2025.0|34.0.1|20240830[/VERSION]
With Material
  .Reset
  .Name "Copper_Annealed"
  .Type "Lossy metal"
  .Sigma "58000000"
  .Mu "1"
  .Create
End With

'@ cst_mcp_4

'[VERSION]2025.0|34.0.1|20240830[/VERSION]
With Brick
  .Reset
  .Name "Ground_Cu"
  .Component "AMC_UnitCell"
  .Material "Copper_Annealed"
  .Xrange "-p_cell/2", "p_cell/2"
  .Yrange "-p_cell/2", "p_cell/2"
  .Zrange "-t_cu", "0"
  .Create
End With

'@ cst_mcp_5

'[VERSION]2025.0|34.0.1|20240830[/VERSION]
With Brick
  .Reset
  .Name "AMC_Substrate"
  .Component "AMC_UnitCell"
  .Material "FR4_Lossy"
  .Xrange "-p_cell/2", "p_cell/2"
  .Yrange "-p_cell/2", "p_cell/2"
  .Zrange "h_air", "h_air+h_amc_sub"
  .Create
End With

'@ cst_mcp_6

'[VERSION]2025.0|34.0.1|20240830[/VERSION]
With Brick
  .Reset
  .Name "AMC_Patch"
  .Component "AMC_UnitCell"
  .Material "Copper_Annealed"
  .Xrange "-w_patch/2", "w_patch/2"
  .Yrange "-w_patch/2", "w_patch/2"
  .Zrange "h_air+h_amc_sub", "h_air+h_amc_sub+t_cu"
  .Create
End With

'@ setup_amc_unitcell

'[VERSION]2025.0|34.0.1|20240830[/VERSION]
Solver.FrequencyRange "1.2", "2.0"

With Boundary
    .Xmin "electric"
    .Xmax "electric"
    .Ymin "magnetic"
    .Ymax "magnetic"
    .Zmin "open"
    .Zmax "open"
    .Xsymmetry "none"
    .Ysymmetry "none"
    .Zsymmetry "none"
End With

With Background
    .Type "Normal"
    .Epsilon "1.0"
    .Mu "1.0"
    .XminSpace "0.0"
    .XmaxSpace "0.0"
    .YminSpace "0.0"
    .YmaxSpace "0.0"
    .ZminSpace "0.0"
    .ZmaxSpace "40.0"
End With

With Port
    .Reset
    .PortNumber "1"
    .Label "AMC_TEM"
    .NumberOfModes "1"
    .AdjustPolarization "False"
    .PolarizationAngle "0.0"
    .ReferencePlaneDistance "-40.0"
    .TextSize "50"
    .Coordinates "Full"
    .Orientation "zmax"
    .PortOnBound "True"
    .ClipPickedPortToBound "False"
    .Xrange "-p_cell/2", "p_cell/2"
    .Yrange "-p_cell/2", "p_cell/2"
    .Zrange "h_air+h_amc_sub+t_cu+40.0", "h_air+h_amc_sub+t_cu+40.0"
    .XrangeAdd "0.0", "0.0"
    .YrangeAdd "0.0", "0.0"
    .ZrangeAdd "0.0", "0.0"
    .SingleEnded "False"
    .Create
End With

With Solver
    .SteadyStateLimit "-40"
    .ActivatePowerLoss1DMonitor "True"
End With

'@ select_solver_type

'[VERSION]2025.0|34.0.1|20240830[/VERSION]
ChangeSolverType "HF Time Domain"

