## GENERAL DESCRIPTION

The 74LVC1G08 provides a single 2-input positive AND gate that is designed for 1.65V to 5.5V $\nabla _ { \mathrm { C C } }$ operation. The d<u>evice</u> features the Boolean function $Y = A \cdot B$ or $Y = \overline{A} + \overline{B}$

The 74LVC1G08 is capable of holding high output drive while low static power dissipation can be maintained over supply voltage operating range.

The 74LVC1G08 is available in Green SC70-5 and SOT-23-5 packages and supports $- 4 0 ^ { \circ } \mathbf { C }$ to $+ 1 2 5 ^ { \circ } C$ temperature range.

## APPLICATIONS

Computing: Server, PC and Notebook

Medical Equipment

Industrial Equipment

Telecom Equipment

Wireless Equipment

Battery Powered Equipment

FUNCTION TABLE

<table><tr><td colspan="2">INPUTS</td><td>OUTPUT</td></tr><tr><td>A</td><td>B</td><td>Y</td></tr><tr><td>H</td><td>H</td><td>H</td></tr><tr><td>L</td><td>X</td><td>L</td></tr><tr><td>X</td><td>L</td><td>L</td></tr></table>

$$
\mathrm{Y} = \mathrm{A} \cdot \mathrm{B} \text {or} \mathrm{Y} = \overline {{\overline {{\mathrm{A}}} + \overline {{\mathrm{B}}}}}
$$

H = High Voltage Level

L = Low Voltage Level

X = Don’t Care

## FEATURES

● **Wide Supply Voltage Range: 1.65V to 5.5V**
● **Inputs Accept Voltages up to 5.5V**
● +24mA/-24mA Output Current at $\mathrm{V_{cc}} = 3.0\mathrm{V}$
● **Low Quiescent Current: ICC = 2μA (MAX)**
● Propagation Delay: 4.0ns (TYP) at $\mathrm { V _ { \mathrm { C C } } } = 3 . 3 \mathrm { V }$
● Support Down Translation to $v _ { c c }$
● **Support Partial-Power-Down Mode, Live Insertion and Back-Drive Protection**
● $- 4 0 ^ { \circ } C$ **to** $+ 1 2 5 ^ { \circ } C$ **Operating Temperature Range**
● **Available in Green SC70-5 and SOT-23-5 Packages**

LOGIC SYMBOL

![](images/page_0_image_body_33.jpg)

<details>
<summary>text_image</summary>

1 A
2 B Y 4
</details>

LOGIC DIAGRAM

![](images/page_0_image_body_35.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["A"] --> C["Central Loop"]
  B["B"] --> C
  C --> D["Output Y"]
```
</details>

PACKAGE/ORDERING INFORMATION

<table><tr><td>MODEL</td><td>PACKAGE DESCRIPTION</td><td>SPECIFIED TEMPERATURE RANGE</td><td>ORDERING NUMBER</td><td>PACKAGE MARKING</td><td>PACKING OPTION</td></tr><tr><td rowspan="2">74LVC1G08</td><td>SC70-5</td><td>-40°C to +125°C</td><td>74LVC1G08XC5G/TR</td><td>07JXX</td><td>Tape and Reel, 3000</td></tr><tr><td>SOT-23-5</td><td>-40°C to +125°C</td><td>74LVC1G08XN5G/TR</td><td>07IXX</td><td>Tape and Reel, 3000</td></tr></table>

## MARKING INFORMATION

NOTE: XX = Date Code.

![](images/page_1_image_body_6.jpg)

<details>
<summary>text_image</summary>

YYY X X
Date Code - Week
Date Code - Year
Serial Number
</details>

Green (RoHS & HSF): SG Micro Corp defines "Green" to mean Pb-Free (RoHS compatible) and free of halogen substances. If you have additional comments or questions, please contact your SGMICRO representative directly.

## ABSOLUTE MAXIMUM RATINGS (1)

Supply Voltage, VCC....... .. -0.5V to 6.5V

Input Voltage, $\mathsf { V } _ { \mathsf { I } } ^ { \mathrm { ~ ( 2 ) ~ } }$ . -0.5V to 6.5V

Output Voltage, $\mathrm { V o } ^ { ( 2 ) }$

High-State or Low-State...... -0.5V to MIN(6.5V, V<sub>CC</sub> + 0.5V)

High-Impedance or Power-Off Mode .............. -0.5V to 6.5V

Junction Temperature (3) ..+150℃

Storage Temperature Range ....................... -65℃ to +150℃

Lead Temperature (Soldering, 10s)... ........................+260℃

ESD Susceptibility

HBM... ..6000V

CDM .. ..1000V

## RECOMMENDED OPERATING CONDITIONS

Supply Voltage, V<sub>CC</sub>........ ....1.65V to 5.5V

Input Voltage, VI..... ...0V to 5.5V

Output Voltage, VO...... .. 0V to V<sub>CC</sub>

Operating Temperature Range .................... -40℃ to +125℃

## OVERSTRESS CAUTION

1. Stresses beyond those listed in Absolute Maximum Ratings may cause permanent damage to the device. Exposureto absolute maximum rating conditions for extended periods may affect reliability. Functional operation of the device at any conditions beyond those indicated in the Recommended Operating Conditions section is not implied.
2. The input and output voltage ratings may be exceeded if the input and output clamp current ratings are observed.
3. The performance capability of a high-performance integrated circuit in conjunction with its thermal environment can create junction temperatures which are detrimental to reliability.

## ESD SENSITIVITY CAUTION

This integrated circuit can be damaged if ESD protections are not considered carefully. SGMICRO recommends that all integrated circuits be handled with appropriate precautions. Failure to observe proper handling and installation procedures can cause damage. ESD damage can range from subtle performance degradation to complete device failure. Precision integrated circuits may be more susceptible to damage because even small parametric changes could cause the device not to meet the published specifications.

## DISCLAIMER

SG Micro Corp reserves the right to make any change in circuit design, or specifications without prior notice.

## PIN CONFIGURATIONS

![](images/page_2_image_body_3.jpg)

<details>
<summary>text_image</summary>

(TOP VIEW)
A 1
B 2
GND 3
SC70-5/SOT-23-5
5 Vcc
4 Y
</details>

## PIN DESCRIPTION

| PIN | NAME | FUNCTION |
| --- | --- | --- |
| 1, 2 | A, B | Data Inputs. |
| 3 | GND | Ground. |
| 4 | Y | Data Output. |
| 5 | $V_{CC}$ | Supply Voltage. |

ELECTRICAL CHARACTERISTICS

(Full = -40℃ to +125℃, all typical values are measured at $T _ { \mathrm { A } } = + 2 5 ^ { \circ } \mathrm { C }$ and $V _ { \mathrm { C C } } = 3 . 3 V ,$ unless otherwise noted.)

<table><tr><td>PARAMETER</td><td>SYMBOL</td><td colspan="2">CONDITIONS</td><td>TEMP</td><td>MIN</td><td>TYP</td><td>MAX</td><td>UNITS</td></tr><tr><td rowspan="4">High-Level Input Voltage</td><td rowspan="4"> $V_{IH}$ </td><td colspan="2"> $V_{CC}=1.65V to 1.95V$ </td><td>Full</td><td>0.67 ×  $V_{CC}$ </td><td></td><td></td><td rowspan="4">V</td></tr><tr><td colspan="2"> $V_{CC}=2.3V to 2.7V$ </td><td>Full</td><td>1.7</td><td></td><td></td></tr><tr><td colspan="2"> $V_{CC}=2.7V to 3.6V$ </td><td>Full</td><td>2.0</td><td></td><td></td></tr><tr><td colspan="2"> $V_{CC}=4.5V to 5.5V$ </td><td>Full</td><td>0.7 ×  $V_{CC}$ </td><td></td><td></td></tr><tr><td rowspan="4">Low-Level Input Voltage</td><td rowspan="4"> $V_{IL}$ </td><td colspan="2"> $V_{CC}=1.65V to 1.95V$ </td><td>Full</td><td></td><td></td><td>0.35 ×  $V_{CC}$ </td><td rowspan="4">V</td></tr><tr><td colspan="2"> $V_{CC}=2.3V to 2.7V$ </td><td>Full</td><td></td><td></td><td>0.7</td></tr><tr><td colspan="2"> $V_{CC}=2.7V to 3.6V$ </td><td>Full</td><td></td><td></td><td>0.8</td></tr><tr><td colspan="2"> $V_{CC}=4.5V to 5.5V$ </td><td>Full</td><td></td><td></td><td>0.3 ×  $V_{CC}$ </td></tr><tr><td rowspan="7">High-Level Output Voltage</td><td rowspan="7"> $V_{OH}$ </td><td rowspan="7"> $V_I=V_{IH} or V_{IL}$ </td><td> $V_{CC}=1.65V to 5.5V, I_{OH}=-100μA$ </td><td>Full</td><td> $V_{CC}-0.1$ </td><td> $V_{CC}-0.01$ </td><td></td><td rowspan="7">V</td></tr><tr><td> $V_{CC}=1.65V, I_{OH}=-4mA$ </td><td>Full</td><td>1.2</td><td>1.55</td><td></td></tr><tr><td> $V_{CC}=2.3V, I_{OH}=-8mA$ </td><td>Full</td><td>1.9</td><td>2.15</td><td></td></tr><tr><td> $V_{CC}=2.7V, I_{OH}=-12mA$ </td><td>Full</td><td>2.2</td><td>2.5</td><td></td></tr><tr><td> $V_{CC}=3.0V, I_{OH}=-16mA$ </td><td>Full</td><td>2.4</td><td>2.7</td><td></td></tr><tr><td> $V_{CC}=3.0V, I_{OH}=-24mA$ </td><td>Full</td><td>2.3</td><td>2.7</td><td></td></tr><tr><td> $V_{CC}=4.5V, I_{OH}=-32mA$ </td><td>Full</td><td>3.8</td><td>4.5</td><td></td></tr><tr><td rowspan="7">Low-Level Output Voltage</td><td rowspan="7"> $V_{OL}$ </td><td rowspan="7"> $V_I=V_{IH} or V_{IL}$ </td><td> $V_{CC}=1.65V to 5.5V, I_{OL}=100μA$ </td><td>Full</td><td></td><td>0.01</td><td>0.1</td><td rowspan="7">V</td></tr><tr><td> $V_{CC}=1.65V, I_{OL}=4mA$ </td><td>Full</td><td></td><td>0.1</td><td>0.45</td></tr><tr><td> $V_{CC}=2.3V, I_{OL}=8mA$ </td><td>Full</td><td></td><td>0.15</td><td>0.3</td></tr><tr><td> $V_{CC}=2.7V, I_{OL}=12mA$ </td><td>Full</td><td></td><td>0.2</td><td>0.4</td></tr><tr><td> $V_{CC}=3.0V, I_{OL}=16mA$ </td><td>Full</td><td></td><td>0.2</td><td>0.4</td></tr><tr><td> $V_{CC}=3.0V, I_{OL}=24mA$ </td><td>Full</td><td></td><td>0.3</td><td>0.55</td></tr><tr><td> $V_{CC}=4.5V, I_{OL}=32mA$ </td><td>Full</td><td></td><td>0.35</td><td>0.55</td></tr><tr><td>Input Leakage Current</td><td> $I_I$ </td><td colspan="2">A or B input,  $V_{CC}=0V to 5.5V, V_I=5.5V or GND$ </td><td>Full</td><td></td><td>±0.1</td><td>±2</td><td>μA</td></tr><tr><td>Power-Off Leakage Current</td><td> $I_{OFF}$ </td><td colspan="2"> $V_{CC}=0V, V_I or V_O=5.5V$ </td><td>Full</td><td></td><td>±0.1</td><td>±2</td><td>μA</td></tr><tr><td>Supply Current</td><td> $I_{CC}$ </td><td colspan="2"> $V_{CC}=1.65V to 5.5V, V_I=5.5V or GND, I_O=0A$ </td><td>Full</td><td></td><td>0.1</td><td>2</td><td>μA</td></tr><tr><td>Additional Supply Current</td><td> $\Delta I_{CC}$ </td><td colspan="2"> $V_{CC}=3.0V to 5.5V, one input at V_I=V_{CC}-0.6V, other inputs at V_{CC} or GND$ </td><td>Full</td><td></td><td>0.1</td><td>5</td><td>μA</td></tr><tr><td>Input Capacitance</td><td> $C_I$ </td><td colspan="2"> $V_{CC}=3.3V, V_I=V_{CC} or GND$ </td><td>+25°C</td><td></td><td>4</td><td></td><td>pF</td></tr></table>

## DYNAMIC CHARACTERISTICS

(See Figure 1 for test circuit. Full = -40℃ to +125℃, all typical values are measured at $\mathsf{T}_{\mathsf{A}} = + 25^{\circ}\mathsf{C},$ unless otherwise noted.)

<table><tr><td>PARAMETER</td><td>SYMBOL</td><td colspan="2">CONDITIONS</td><td>TEMP</td><td> $MIN^{(1)}$ </td><td>TYP</td><td> $MAX^{(1)}$ </td><td>UNITS</td></tr><tr><td rowspan="4"> $Propagation\ Delay^{(2)}$ </td><td rowspan="4"> $t_{PD}$ </td><td rowspan="4">A or B to Y, see Table 1</td><td> $V_{CC}=1.8V±0.15V$ </td><td>Full</td><td>1.0</td><td>8.25</td><td>16.5</td><td rowspan="4">ns</td></tr><tr><td> $V_{CC}=2.5V±0.2V$ </td><td>Full</td><td>0.5</td><td>4.75</td><td>9.0</td></tr><tr><td> $V_{CC}=3.3V±0.3V$ </td><td>Full</td><td>0.5</td><td>4.00</td><td>8.0</td></tr><tr><td> $V_{CC}=5.0V±0.5V$ </td><td>Full</td><td>0.5</td><td>4.00</td><td>7.5</td></tr><tr><td rowspan="4"> $Power\ Dissipation\ Capacitance^{(3)}$ </td><td rowspan="4"> $C_{PD}$ </td><td rowspan="4">f = 10MHz</td><td> $V_{CC}=1.8V$ </td><td>+25°C</td><td></td><td>31</td><td></td><td rowspan="4">pF</td></tr><tr><td> $V_{CC}=2.5V$ </td><td>+25°C</td><td></td><td>30</td><td></td></tr><tr><td> $V_{CC}=3.3V$ </td><td>+25°C</td><td></td><td>29</td><td></td></tr><tr><td> $V_{CC}=5.0V$ </td><td>+25°C</td><td></td><td>34</td><td></td></tr></table>

## NOTES:

1. Specified by design and characterization; not production tested.
2. t<sub>PD</sub> is the same as t<sub>PLH</sub> and t<sub>PHL</sub>.
3. C<sub>PD</sub> is used to determine the dynamic power dissipation $\mathsf { ( P _ { D } }$ in μW).

$$
P _ {D} = C _ {P D} \times V _ {C C} ^ {2} \times f _ {i} \times N + \Sigma (C _ {L} \times V _ {C C} ^ {2} \times f _ {o})
$$

where:

f<sub>i</sub> = Input frequency in MHz.

f<sub>o</sub> = Output frequency in MHz.

C<sub>L</sub> = Output load capacitance in pF.

V<sub>CC</sub> = Supply voltage in Volts.

N = Number of inputs switching.

$\Sigma ( C _ { L } \times V _ { C C } ^ { 2 } \times f _ { 0 } ) = S$ um of outputs.

## TEST CIRCUIT

![](images/page_5_image_body_3.jpg)

Test conditions are given in Table 1.

Definitions for test circuit:

R<sub>L</sub>: Load resistance.

$\mathbb { C } _ { \mathsf { L } } ;$ Load capacitance (includes jig and probe).

$\mathsf { R r } ;$ Termination resistance (equals to output impedance Zo of the pulse generator).

V<sub>EXT</sub>: External voltage is used to measure switching times.

Figure 1. Test Circuit for Measuring Switching Times

Table 1. Test Conditions

<table><tr><td>SUPPLY VOLTAGE</td><td colspan="2">INPUT</td><td colspan="2">LOAD</td><td> $V_{EXT}$ </td></tr><tr><td> $V_{CC}$ </td><td> $V_I$ </td><td> $t_R, t_F$ </td><td> $C_L$ </td><td> $R_L$ </td><td> $t_{PLH}, t_{PHL}$ </td></tr><tr><td>1.8V ± 0.15V</td><td> $V_{CC}$ </td><td>≤ 2.0ns</td><td>30pF</td><td>1kΩ</td><td>Open</td></tr><tr><td>2.5V ± 0.2V</td><td> $V_{CC}$ </td><td>≤ 2.0ns</td><td>30pF</td><td>500Ω</td><td>Open</td></tr><tr><td>3.3V ± 0.3V</td><td>3.0V</td><td>≤ 2.5ns</td><td>50pF</td><td>500Ω</td><td>Open</td></tr><tr><td>5.0V ± 0.5V</td><td> $V_{CC}$ </td><td>≤ 2.5ns</td><td>50pF</td><td>500Ω</td><td>Open</td></tr></table>

## WAVEFORMS

![](images/page_6_image_body_3.jpg)

<details>
<summary>text_image</summary>

V_I
A or B Input
GND
V_OH
Y Output
V_OL
V_M
t_PHL
V_M
t_PLH
V_M
</details>

Test conditions are given in Table 1.

Measurement points are given in Table 2.

Logic levels: $\nabla _ { \mathsf { O L } }$ and $\mathsf { V } _ { \mathsf { O H } }$ are typical output voltage levels that occur with the output load.

Figure 2. Input (A or B) to Output (Y) Propagation Delays

Table 2. Measurement Points

<table><tr><td>SUPPLY VOLTAGE</td><td colspan="2">INPUT</td><td>OUTPUT</td></tr><tr><td> $V_{CC}$ </td><td> $V_I$ </td><td> $V_M^{(1)}$ </td><td> $V_M$ </td></tr><tr><td>1.8V ± 0.15V</td><td> $V_{CC}$ </td><td>0.5 ×  $V_{CC}$ </td><td>0.5 ×  $V_{CC}$ </td></tr><tr><td>2.5V ± 0.2V</td><td> $V_{CC}$ </td><td>0.5 ×  $V_{CC}$ </td><td>0.5 ×  $V_{CC}$ </td></tr><tr><td>3.3V ± 0.3V</td><td>3.0V</td><td>1.5V</td><td>1.5V</td></tr><tr><td>5.0V ± 0.5V</td><td> $V_{CC}$ </td><td>0.5 ×  $V_{CC}$ </td><td>0.5 ×  $V_{CC}$ </td></tr></table>

## NOTE:

1. The measurement points should be V<sub>IH</sub> or V<sub>IL</sub> when the input rising or falling time exceeds 2.5ns.

## REVISION HISTORY

NOTE: Page numbers for previous revisions may differ from page numbers in the current version.

**Changes from Original (JANUARY 2024) to REV.A**

**Page**

Changed from product preview to production data.. . All

## PACKAGE OUTLINE DIMENSIONS

## SC70-5

![](images/page_7_image_body_3.jpg)

<details>
<summary>text_image</summary>

D
e1
e
E1
E
b
</details>

![](images/page_7_chart_body_4.jpg)

<details>
<summary>wireframe</summary>

| Section | Top Side Value | Bottom Side Value |
| --- | --- | --- |
| Left (Top) | 0.65 | — |
| Middle (Top) | — | 1.9 |
| Right (Bottom) | — | 0.75 |
| Bottom (Bottom) | — | 0.4 |
| Right (Bottom) | — | 1.3 |
</details>

RECOMMENDED LAND PATTERN (Unit: mm)

![](images/page_7_image_body_6.jpg)

<details>
<summary>text_image</summary>

A1
A2
A
</details>

![](images/page_7_image_body_7.jpg)

<details>
<summary>text_image</summary>

L
L1
θ
0.20
c
</details>

<table><tr><td rowspan="2">Symbol</td><td colspan="2">DimensionsIn Millimeters</td><td colspan="2">DimensionsIn Inches</td></tr><tr><td>MIN</td><td>MAX</td><td>MIN</td><td>MAX</td></tr><tr><td>A</td><td>0.800</td><td>1.100</td><td>0.031</td><td>0.043</td></tr><tr><td>A1</td><td>0.000</td><td>0.100</td><td>0.000</td><td>0.004</td></tr><tr><td>A2</td><td>0.800</td><td>1.000</td><td>0.031</td><td>0.039</td></tr><tr><td>b</td><td>0.150</td><td>0.350</td><td>0.006</td><td>0.014</td></tr><tr><td>c</td><td>0.080</td><td>0.220</td><td>0.003</td><td>0.009</td></tr><tr><td>D</td><td>2.000</td><td>2.200</td><td>0.079</td><td>0.087</td></tr><tr><td>E</td><td>1.150</td><td>1.350</td><td>0.045</td><td>0.053</td></tr><tr><td>E1</td><td>2.150</td><td>2.450</td><td>0.085</td><td>0.096</td></tr><tr><td>e</td><td colspan="2">0.65 TYP</td><td colspan="2">0.026 TYP</td></tr><tr><td>e1</td><td colspan="2">1.300 BSC</td><td colspan="2">0.051 BSC</td></tr><tr><td>L</td><td colspan="2">0.525 REF</td><td colspan="2">0.021 REF</td></tr><tr><td>L1</td><td>0.260</td><td>0.460</td><td>0.010</td><td>0.018</td></tr><tr><td>θ</td><td>0°</td><td>8°</td><td>0°</td><td>8°</td></tr></table>

NOTES:

1. Body dimensions do not include mode flash or protrusion.

2. This drawing is subject to change without notice.

## PACKAGE OUTLINE DIMENSIONS

## SOT-23-5

![](images/page_8_image_body_3.jpg)

<details>
<summary>text_image</summary>

D
e1
E1
E
b
e
</details>

![](images/page_8_chart_body_4.jpg)

<details>
<summary>wireframe</summary>

| Component | Dimension 1 | Dimension 2 | Dimension 3 | Dimension 4 |
| --- | --- | --- | --- | --- |
| Top | 1.90 | — | — | — |
| Middle-Top | — | — | — | — |
| Bottom-Left | 0.99 | — | — | — |
| Bottom-Middle | — | 0.69 | — | — |
| Bottom-Right | — | — | 0.95 | — |
| Total Height | 2.59 | — | — | — |
</details>

RECOMMENDED LAND PATTERN (Unit: mm)

![](images/page_8_image_body_6.jpg)

<details>
<summary>text_image</summary>

A
A2
A1
CCC C
SEATING PLANE
C
</details>

![](images/page_8_image_body_7.jpg)

<details>
<summary>text_image</summary>

L
θ
0.25
c
</details>

<table><tr><td rowspan="2">Symbol</td><td colspan="3">Dimensions In Millimeters</td></tr><tr><td>MIN</td><td>MOD</td><td>MAX</td></tr><tr><td>A</td><td>-</td><td>-</td><td>1.450</td></tr><tr><td>A1</td><td>0.000</td><td>-</td><td>0.150</td></tr><tr><td>A2</td><td>0.900</td><td>-</td><td>1.300</td></tr><tr><td>b</td><td>0.300</td><td>-</td><td>0.500</td></tr><tr><td>c</td><td>0.080</td><td>-</td><td>0.220</td></tr><tr><td>D</td><td>2.750</td><td>-</td><td>3.050</td></tr><tr><td>E</td><td>1.450</td><td>-</td><td>1.750</td></tr><tr><td>E1</td><td>2.600</td><td>-</td><td>3.000</td></tr><tr><td>e</td><td colspan="3">0.950 BSC</td></tr><tr><td>e1</td><td colspan="3">1.900 BSC</td></tr><tr><td>L</td><td>0.300</td><td>-</td><td>0.600</td></tr><tr><td>θ</td><td>0°</td><td>-</td><td>8°</td></tr><tr><td>ccc</td><td colspan="3">0.100</td></tr></table>

NOTES:

1. This drawing is subject to change without notice.

2. The dimensions do not include mold flashes, protrusions or gate burrs.

3. Reference JEDEC MO-178.

## TAPE AND REEL INFORMATION

REEL DIMENSIONS

![](images/page_9_image_body_3.jpg)

<details>
<summary>text_image</summary>

Reel Diameter
Reel Width (W1)
</details>

TAPE DIMENSIONS

![](images/page_9_image_body_5.jpg)

<details>
<summary>text_image</summary>

P2
P0
W
Q1 Q2
Q3 Q4
Q1 Q2
Q3 Q4
Q1 Q2
Q3 Q4
B0
P1
A0
K0
DIRECTION OF FEED
</details>

NOTE: The picture is only for reference. Please make the object as the standard.

KEY PARAMETER LIST OF TAPE AND REEL

| Package Type | Reel Diameter | Reel Width W1 (mm) | A0 (mm) | B0 (mm) | K0 (mm) | P0 (mm) | P1 (mm) | P2 (mm) | W (mm) | Pin1 Quadrant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SC70-5 | 7" | 9.5 | 2.40 | 2.50 | 1.20 | 4.0 | 4.0 | 2.0 | 8.0 | Q3 |
| SOT-23-5 | 7" | 9.5 | 3.20 | 3.20 | 1.40 | 4.0 | 4.0 | 2.0 | 8.0 | Q3 |

D000

CARTON BOX DIMENSIONS

![](images/page_10_image_body_2.jpg)

<details>
<summary>text_image</summary>

W
L
H
</details>

NOTE: The picture is only for reference. Please make the object as the standard.

KEY PARAMETER LIST OF CARTON BOX

| Reel Type | Length (mm) | Width (mm) | Height (mm) | Pizza/Carton |
| --- | --- | --- | --- | --- |
| 7" (Option) | 368 | 227 | 224 | 8 |
| 7" | 442 | 410 | 224 | 18 |

D000