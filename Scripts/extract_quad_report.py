import sys, math, cmath
sys.path.append(r'C:\Program Files (x86)\CST Studio Suite 2025\AMD64\python_cst_libraries')
import cst.interface, cst.results

prj_path = sys.argv[1] if len(sys.argv) > 1 else r'D:\AI-Workspace\CST-Projects\LBand_FINAL_SOTA_NOM.cst'
de = cst.interface.DesignEnvironment.connect(11540)
prj = de.get_open_project(prj_path)
m3d = prj.model3d

res = cst.results.ProjectFile(prj_path, allow_interactive=True)
s11 = res.get_3d().get_result_item(r"1D Results\S-Parameters\S1,1")
s21 = res.get_3d().get_result_item(r"1D Results\S-Parameters\S2,1")
s22 = res.get_3d().get_result_item(r"1D Results\S-Parameters\S2,2")
xf = s11.get_xdata()
y11 = s11.get_ydata()
y21 = s21.get_ydata()
y22 = s22.get_ydata()

freqs = [1.52, 1.575, 1.615, 1.66, 1.71]
print("=== S-PARAMETERS & ACTIVE S (0 deg / -90 deg) ===")
print(f"{'Freq(GHz)':>9} | {'S11(dB)':>8} | {'S22(dB)':>8} | {'S21(dB)':>8} | {'ActS1(dB)':>9}")
print("-" * 55)
for f in freqs:
    idx = min(range(len(xf)), key=lambda i: abs(xf[i] - f))
    v11, v21, v22 = y11[idx], y21[idx], y22[idx]
    act1 = v11 + v21 * (-1j)
    print(f"{xf[idx]:9.3f} | {20*math.log10(max(abs(v11),1e-9)):8.2f} | {20*math.log10(max(abs(v22),1e-9)):8.2f} | {20*math.log10(max(abs(v21),1e-9)):8.2f} | {20*math.log10(max(abs(act1),1e-9)):9.2f}")

def export_ff(f, port):
    out_file = rf"D:\AI-Workspace\Projects\LBand_AMC_RHCP\ff_q_p{port}_{f}.txt"
    vba = f'''
Sub Main()
    SelectTreeItem "Farfields\\farfield (f={f}) [{port}]"
    With FarfieldPlot
        .Reset
        .Plottype "3d"
        .SetPlotMode "realized gain"
        .SetScaleLinear "False"
        .Step "180"
        .Step2 "180"
        .Plot
    End With
    With ASCIIExport
        .Reset
        .FileName "{out_file}"
        .Execute
    End With
End Sub
'''
    m3d._execute_vba_code(vba)
    with open(out_file) as fp:
        lines = [l.strip() for l in fp if l.strip() and not l.startswith("Theta") and not l.startswith("-")]
    r0 = [float(x) for x in lines[0].split()]
    r180 = [float(x) for x in lines[-1].split()]
    def to_c(r):
        et = (10.0**(r[3]/20.0)) * cmath.exp(1j * math.radians(r[4]))
        ep = (10.0**(r[5]/20.0)) * cmath.exp(1j * math.radians(r[6]))
        return et, ep
    return to_c(r0), to_c(r180)

print(f"\n=== FARFIELD QUADRATURE RHCP (Port 1: 0 deg, Port 2: -90 deg | 0 PEC, Lossy FR-4 + Real 1 oz Cu) ===")
print(f"{'Freq(GHz)':>9} | {'RHCP(dBic)':>10} | {'LHCP(dBic)':>10} | {'XPD(dB)':>8} | {'AR(dB)':>7} | {'F/B(dB)':>8}")
print("-" * 68)

for f in freqs:
    (et1_0, ep1_0), (et1_b, ep1_b) = export_ff(f, 1)
    (et2_0, ep2_0), (et2_b, ep2_b) = export_ff(f, 2)
    # Superposition: E_quad = (E1 + exp(-j*90)*E2) / sqrt(2)
    et_0 = (et1_0 - 1j * et2_0) / math.sqrt(2.0)
    ep_0 = (ep1_0 - 1j * ep2_0) / math.sqrt(2.0)
    et_b = (et1_b - 1j * et2_b) / math.sqrt(2.0)
    ep_b = (ep1_b - 1j * ep2_b) / math.sqrt(2.0)

    e_rhcp = (et_0 + 1j * ep_0) / math.sqrt(2.0)
    e_lhcp = (et_0 - 1j * ep_0) / math.sqrt(2.0)
    g_rhcp = 20.0 * math.log10(max(abs(e_rhcp), 1e-12))
    g_lhcp = 20.0 * math.log10(max(abs(e_lhcp), 1e-12))
    g_tot_0 = 10.0 * math.log10(max(abs(et_0)**2 + abs(ep_0)**2, 1e-12))
    g_tot_b = 10.0 * math.log10(max(abs(et_b)**2 + abs(ep_b)**2, 1e-12))
    xpd = g_rhcp - g_lhcp
    er, el = abs(e_rhcp), abs(e_lhcp)
    ar_db = 20.0 * math.log10((er + el) / max(abs(er - el), 1e-9))
    fb = g_tot_0 - g_tot_b
    print(f"{f:9.3f} | {g_rhcp:10.2f} | {g_lhcp:10.2f} | {xpd:8.2f} | {ar_db:7.2f} | {fb:8.2f}")
