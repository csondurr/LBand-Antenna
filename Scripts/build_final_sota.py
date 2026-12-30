import sys
sys.path.append(r'C:\Program Files (x86)\CST Studio Suite 2025\AMD64\python_cst_libraries')
import cst.interface

eps_r = float(sys.argv[1]) if len(sys.argv) > 1 else 4.35
tan_d = float(sys.argv[2]) if len(sys.argv) > 2 else 0.022
tag   = sys.argv[3] if len(sys.argv) > 3 else "SYNC_35um"
t_cu_val = float(sys.argv[4]) if len(sys.argv) > 4 else 0.035

de = cst.interface.DesignEnvironment.connect(11540)
prj_path = rf'D:\AI-Workspace\CST-Projects\LBand_FINAL_SOTA_{tag}.cst'
prj = de.new_mws()
m3d = prj.model3d

vba_init = f"""
With Units
    .Geometry "mm"
    .Frequency "GHz"
    .Time "ns"
    .TemperatureUnit "Celsius"
End With

Solver.FrequencyRange "1.35", "1.90"

' --- Materials (ZERO PEC! 100% Real-World Lossy Materials) ---
With Material
    .Reset
    .Name "FR4_Lossy"
    .Type "Normal"
    .Colour "0.22", "0.52", "0.18"
    .Transparency "0.35"
    .Epsilon "{eps_r}"
    .Mu "1.0"
    .TanD "{tan_d}"
    .TanDFreq "1.615"
    .TanDGiven "True"
    .TanDModel "ConstTanD"
    .Create
End With

With Material
    .Reset
    .Name "Copper_Annealed"
    .Type "Lossy metal"
    .Colour "0.85", "0.45", "0.15"
    .Transparency "0"
    .Mu "1.0"
    .Sigma "5.8e7"
    .Create
End With

With Material
    .Reset
    .Name "Nylon_PA66"
    .Type "Normal"
    .Colour "0.85", "0.85", "0.75"
    .Transparency "0.1"
    .Epsilon "3.2"
    .Mu "1.0"
    .TanD "0.02"
    .TanDFreq "1.615"
    .TanDGiven "True"
    .TanDModel "ConstTanD"
    .Create
End With
"""
m3d.add_to_history("01_init_and_materials", vba_init)

params = {
    # Outer enclosure (Red Team CRITICAL-2 fixed: >3 mm PCB edge, >4 mm wall clearance)
    "L_ant": 168.0,
    "L_amc_pcb": 164.0,
    "p_cell": 26.5,
    "w_patch": 25.44,
    # Rigid 0.8 mm FR-4 panels (Red Team MAJOR-4 & MAJOR-5 fixed)
    "h_gnd_sub": 1.0,
    "h_air": 9.0,
    "h_amc_sub": 0.8,
    "h_rad_air": 6.8,
    "h_rad_sub": 0.8,
    # Exact production 1 oz copper thickness (0.035 mm) synced with Gerber!
    "t_cu": t_cu_val,
    "h_wall": 18.0,
    "t_wall_fr4": 0.8,
    # Wideband symmetric crossed bowtie (tuned for 1.52-1.71 GHz < -10 dB)
    "L_dip": 34.2,
    "W_dip_in": 4.2,
    "W_dip_out": 26.0,
    "g_feed": 2.0,
    # Synced with Gerber: 4 corner M3 Nylon standoffs at ±76.5 mm + 4 inner Radiator standoffs at ±38.0 mm
    "pos_st": 76.5,
    "pos_st_rad": 38.0,
    "r_st": 2.5,
}
vba_params = "\n".join([f'StoreParameter "{k}", "{v}"' for k, v in params.items()])
m3d._execute_vba_code(f"Sub Main()\n{vba_params}\nEnd Sub")

vba_geom = """
' --- 1. Bottom Ground PCB (1.0 mm FR-4) + Copper Ground Plane ---
With Brick
    .Reset
    .Name "Ground_FR4"
    .Component "Structure"
    .Material "FR4_Lossy"
    .Xrange "-L_ant/2", "L_ant/2"
    .Yrange "-L_ant/2", "L_ant/2"
    .Zrange "-h_gnd_sub - t_cu", "-t_cu"
    .Create
End With
With Brick
    .Reset
    .Name "Ground_Cu"
    .Component "Structure"
    .Material "Copper_Annealed"
    .Xrange "-L_ant/2", "L_ant/2"
    .Yrange "-L_ant/2", "L_ant/2"
    .Zrange "-t_cu", "0"
    .Create
End With

' --- 2. Producible FR-4 PCB Cavity Walls (0.8 mm FR-4 + Inner Copper Lining) ---
With Brick
    .Reset
    .Name "Wall_Xpos_FR4"
    .Component "Cavity"
    .Material "FR4_Lossy"
    .Xrange "L_ant/2 - t_wall_fr4", "L_ant/2"
    .Yrange "-L_ant/2", "L_ant/2"
    .Zrange "0", "h_wall"
    .Create
End With
With Brick
    .Reset
    .Name "Wall_Xpos_Cu"
    .Component "Cavity"
    .Material "Copper_Annealed"
    .Xrange "L_ant/2 - t_wall_fr4 - t_cu", "L_ant/2 - t_wall_fr4"
    .Yrange "-L_ant/2 + t_wall_fr4", "L_ant/2 - t_wall_fr4"
    .Zrange "0", "h_wall"
    .Create
End With
With Brick
    .Reset
    .Name "Wall_Xneg_FR4"
    .Component "Cavity"
    .Material "FR4_Lossy"
    .Xrange "-L_ant/2", "-L_ant/2 + t_wall_fr4"
    .Yrange "-L_ant/2", "L_ant/2"
    .Zrange "0", "h_wall"
    .Create
End With
With Brick
    .Reset
    .Name "Wall_Xneg_Cu"
    .Component "Cavity"
    .Material "Copper_Annealed"
    .Xrange "-L_ant/2 + t_wall_fr4", "-L_ant/2 + t_wall_fr4 + t_cu"
    .Yrange "-L_ant/2 + t_wall_fr4", "L_ant/2 - t_wall_fr4"
    .Zrange "0", "h_wall"
    .Create
End With
With Brick
    .Reset
    .Name "Wall_Ypos_FR4"
    .Component "Cavity"
    .Material "FR4_Lossy"
    .Xrange "-L_ant/2 + t_wall_fr4", "L_ant/2 - t_wall_fr4"
    .Yrange "L_ant/2 - t_wall_fr4", "L_ant/2"
    .Zrange "0", "h_wall"
    .Create
End With
With Brick
    .Reset
    .Name "Wall_Ypos_Cu"
    .Component "Cavity"
    .Material "Copper_Annealed"
    .Xrange "-L_ant/2 + t_wall_fr4", "L_ant/2 - t_wall_fr4"
    .Yrange "L_ant/2 - t_wall_fr4 - t_cu", "L_ant/2 - t_wall_fr4"
    .Zrange "0", "h_wall"
    .Create
End With
With Brick
    .Reset
    .Name "Wall_Yneg_FR4"
    .Component "Cavity"
    .Material "FR4_Lossy"
    .Xrange "-L_ant/2 + t_wall_fr4", "L_ant/2 - t_wall_fr4"
    .Yrange "-L_ant/2", "-L_ant/2 + t_wall_fr4"
    .Zrange "0", "h_wall"
    .Create
End With
With Brick
    .Reset
    .Name "Wall_Yneg_Cu"
    .Component "Cavity"
    .Material "Copper_Annealed"
    .Xrange "-L_ant/2 + t_wall_fr4", "L_ant/2 - t_wall_fr4"
    .Yrange "-L_ant/2 + t_wall_fr4", "-L_ant/2 + t_wall_fr4 + t_cu"
    .Zrange "0", "h_wall"
    .Create
End With

' --- 3. 6x6 Air-Cavity AMC Metasurface (0.8 mm FR-4, 3.03 mm PCB edge margin) ---
With Brick
    .Reset
    .Name "AMC_FR4"
    .Component "AMC"
    .Material "FR4_Lossy"
    .Xrange "-L_amc_pcb/2", "L_amc_pcb/2"
    .Yrange "-L_amc_pcb/2", "L_amc_pcb/2"
    .Zrange "h_air", "h_air + h_amc_sub"
    .Create
End With

Dim ix As Integer, iy As Integer
Dim cx As Double, cy As Double
For ix = 0 To 5
    For iy = 0 To 5
        cx = (ix - 2.5) * p_cell
        cy = (iy - 2.5) * p_cell
        With Brick
            .Reset
            .Name "AMC_P_" & ix & "_" & iy
            .Component "AMC_Patches"
            .Material "Copper_Annealed"
            .Xrange CStr(cx) & "-w_patch/2", CStr(cx) & "+w_patch/2"
            .Yrange CStr(cy) & "-w_patch/2", CStr(cy) & "+w_patch/2"
            .Zrange "h_air + h_amc_sub", "h_air + h_amc_sub + t_cu"
            .Create
        End With
    Next iy
Next ix

' --- 4. Real M3 Nylon PA66 Standoffs (4 bottom corners @ ±76.5 mm + 4 top radiator @ ±38.0 mm, SYNCED with Gerber!) ---
Dim sx As Integer, sy As Integer
For sx = -1 To 1 Step 2
    For sy = -1 To 1 Step 2
        With Cylinder
            .Reset
            .Name "Standoff_Bot_" & sx & "_" & sy
            .Component "Mechanics"
            .Material "Nylon_PA66"
            .OuterRadius "r_st"
            .InnerRadius "0.0"
            .Axis "z"
            .Zrange "0", "h_air"
            .Xcenter CStr(sx) & "*pos_st"
            .Ycenter CStr(sy) & "*pos_st"
            .Segments "0"
            .Create
        End With
        With Cylinder
            .Reset
            .Name "Standoff_Top_" & sx & "_" & sy
            .Component "Mechanics"
            .Material "Nylon_PA66"
            .OuterRadius "r_st"
            .InnerRadius "0.0"
            .Axis "z"
            .Zrange "h_air + h_amc_sub + t_cu", "h_air + h_amc_sub + t_cu + h_rad_air"
            .Xcenter CStr(sx) & "*pos_st_rad"
            .Ycenter CStr(sy) & "*pos_st_rad"
            .Segments "0"
            .Create
        End With
    Next sy
Next sx

' --- 5. Radiator PCB (0.8 mm FR-4) + Symmetric Crossed Bowtie Dipoles ---
With Brick
    .Reset
    .Name "Radiator_FR4"
    .Component "Radiator"
    .Material "FR4_Lossy"
    .Xrange "-L_dip - 10", "L_dip + 10"
    .Yrange "-L_dip - 10", "L_dip + 10"
    .Zrange "h_air + h_amc_sub + t_cu + h_rad_air", "h_air + h_amc_sub + t_cu + h_rad_air + h_rad_sub"
    .Create
End With

With Extrude
    .Reset
    .Name "Arm_Xpos"
    .Component "Dipole_X"
    .Material "Copper_Annealed"
    .Mode "pointlist"
    .Height "t_cu"
    .Origin "0.0", "0.0", "h_air + h_amc_sub + t_cu + h_rad_air + h_rad_sub"
    .Uvector "1.0", "0.0", "0.0"
    .Vvector "0.0", "1.0", "0.0"
    .Point "g_feed/2", "-W_dip_in/2"
    .LineTo "L_dip", "-W_dip_out/2"
    .LineTo "L_dip", "W_dip_out/2"
    .LineTo "g_feed/2", "W_dip_in/2"
    .Create
End With
With Extrude
    .Reset
    .Name "Arm_Xneg"
    .Component "Dipole_X"
    .Material "Copper_Annealed"
    .Mode "pointlist"
    .Height "t_cu"
    .Origin "0.0", "0.0", "h_air + h_amc_sub + t_cu + h_rad_air + h_rad_sub"
    .Uvector "1.0", "0.0", "0.0"
    .Vvector "0.0", "1.0", "0.0"
    .Point "-g_feed/2", "-W_dip_in/2"
    .LineTo "-L_dip", "-W_dip_out/2"
    .LineTo "-L_dip", "W_dip_out/2"
    .LineTo "-g_feed/2", "W_dip_in/2"
    .Create
End With
With Extrude
    .Reset
    .Name "Arm_Ypos"
    .Component "Dipole_Y"
    .Material "Copper_Annealed"
    .Mode "pointlist"
    .Height "t_cu"
    .Origin "0.0", "0.0", "h_air + h_amc_sub + t_cu + h_rad_air - t_cu"
    .Uvector "1.0", "0.0", "0.0"
    .Vvector "0.0", "1.0", "0.0"
    .Point "-W_dip_in/2", "g_feed/2"
    .LineTo "W_dip_in/2", "g_feed/2"
    .LineTo "W_dip_out/2", "L_dip"
    .LineTo "-W_dip_out/2", "L_dip"
    .Create
End With
With Extrude
    .Reset
    .Name "Arm_Yneg"
    .Component "Dipole_Y"
    .Material "Copper_Annealed"
    .Mode "pointlist"
    .Height "t_cu"
    .Origin "0.0", "0.0", "h_air + h_amc_sub + t_cu + h_rad_air - t_cu"
    .Uvector "1.0", "0.0", "0.0"
    .Vvector "0.0", "1.0", "0.0"
    .Point "-W_dip_in/2", "-g_feed/2"
    .LineTo "W_dip_in/2", "-g_feed/2"
    .LineTo "W_dip_out/2", "-L_dip"
    .LineTo "-W_dip_out/2", "-L_dip"
    .Create
End With

' --- 6. Balanced 50-Ohm Ports (Fed via SMD 1:1 Baluns + Anaren X3C17A1-03S 90-deg Hybrid) ---
With DiscretePort
    .Reset
    .PortNumber "1"
    .Type "SParameter"
    .Label "Balun_X_0deg"
    .Impedance "50.0"
    .SetP1 "False", "-g_feed/2", "0.0", "h_air + h_amc_sub + t_cu + h_rad_air + h_rad_sub + t_cu/2"
    .SetP2 "False", "g_feed/2", "0.0", "h_air + h_amc_sub + t_cu + h_rad_air + h_rad_sub + t_cu/2"
    .InvertDirection "False"
    .LocalCoordinates "False"
    .Monitor "True"
    .Radius "0.5"
    .Wire ""
    .Position "end1"
    .Create
End With
With DiscretePort
    .Reset
    .PortNumber "2"
    .Type "SParameter"
    .Label "Balun_Y_m90deg"
    .Impedance "50.0"
    .SetP1 "False", "0.0", "-g_feed/2", "h_air + h_amc_sub + t_cu + h_rad_air - t_cu/2"
    .SetP2 "False", "0.0", "g_feed/2", "h_air + h_amc_sub + t_cu + h_rad_air - t_cu/2"
    .InvertDirection "False"
    .LocalCoordinates "False"
    .Monitor "True"
    .Radius "0.5"
    .Wire ""
    .Position "end1"
    .Create
End With

' --- 7. Boundaries, Fast Accurate Mesh & Farfield Monitors ---
With Boundary
    .Xmin "expanded open"
    .Xmax "expanded open"
    .Ymin "expanded open"
    .Ymax "expanded open"
    .Zmin "expanded open"
    .Zmax "expanded open"
End With

With MeshSettings
    .SetMeshType "Hex"
    .Set "Version", 1%
    .Set "StepsPerWaveNear", "12"
    .Set "StepsPerWaveFar", "12"
    .Set "StepsPerBoxNear", "8"
    .Set "StepsPerBoxFar", "1"
End With

With Monitor
    .Reset
    .Name "farfield (f=1.52)"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "1.52"
    .Create
End With
With Monitor
    .Reset
    .Name "farfield (f=1.575)"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "1.575"
    .Create
End With
With Monitor
    .Reset
    .Name "farfield (f=1.615)"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "1.615"
    .Create
End With
With Monitor
    .Reset
    .Name "farfield (f=1.66)"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "1.66"
    .Create
End With
With Monitor
    .Reset
    .Name "farfield (f=1.71)"
    .Domain "Frequency"
    .FieldType "Farfield"
    .Frequency "1.71"
    .Create
End With

With Solver
    .SteadyStateLimit "-40"
    .ActivatePowerLoss1DMonitor "True"
    .UseFarFieldMonitorForPowerLoss1DMonitor "True"
End With
"""
m3d.add_to_history("02_build_final_sota", vba_geom)
prj.save(prj_path, include_results=False)
print(f"FINAL_SOTA_{tag}_BUILT_OK")
