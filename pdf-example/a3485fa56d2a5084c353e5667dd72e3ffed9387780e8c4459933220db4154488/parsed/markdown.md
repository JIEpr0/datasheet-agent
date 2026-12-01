## 1. General description

The 74LVC1G08 provides one 2-input AND function.

Inputs can be driven from either 3.3 V or 5 V devices. This feature allows the use of these devices as translators in mixed 3.3 V and 5 V applications.

Schmitt trigger action at all inputs makes the circuit tolerant of slower input rise and fall time.

This device is fully specified for partial power-down applications using I<sub>OFF</sub>.

The I<sub>OFF</sub> circuitry disables the output, preventing the damaging backflow current through the device when it is powered down.

## 2. Features

■ Wide supply voltage range from 1.65 V to 5.5 V
■ High noise immunity
■ Complies with JEDEC standard:

◆ JESD8-7 (1.65 V to 1.95 V)
◆ JESD8-5 (2.3 V to 2.7 V)
◆ JESD8-B/JESD36 (2.7 V to 3.6 V)

■ ±24 mA output drive (V<sub>CC</sub> = 3.0 V)
■ CMOS low power consumption
■ Latch-up performance ≤ 250 mA
■ Direct interface with TTL levels
■ Inputs accept voltages up to 5 V
■ ESD protection:

◆ HBM JESD22-A114E exceeds 2000 V
◆ MM JESD22-A115-A exceeds 200 V

■ Multiple package options
■ Specified from −40 °C to +85 °C and −40 °C to +125 °C

## 3. Ordering information

Table 1. Ordering information

<table><tr><td rowspan="2">Type number</td><td colspan="4">Package</td></tr><tr><td>Temperature range</td><td>Name</td><td>Description</td><td>Version</td></tr><tr><td>74LVC1G08GW</td><td>-40 °C to +125 °C</td><td>TSSOP5</td><td>plastic thin shrink small outline package; 5 leads; body width 1.25 mm</td><td>SOT353-1</td></tr><tr><td>74LVC1G08GV</td><td>-40 °C to +125 °C</td><td>SC-74A</td><td>plastic surface-mounted package; 5 leads</td><td>SOT753</td></tr><tr><td>74LVC1G08GM</td><td>-40 °C to +125 °C</td><td>XSON6</td><td>plastic extremely thin small outline package; no leads; 6 terminals; body 1 × 1.45 × 0.5 mm</td><td>SOT886</td></tr><tr><td>74LVC1G08GF</td><td>-40 °C to +125 °C</td><td>XSON6</td><td>plastic extremely thin small outline package; no leads; 6 terminals; body 1 × 1 × 0.5 mm</td><td>SOT891</td></tr></table>

## 4. Marking

Table 2. Marking

| Type number | Marking code |
| --- | --- |
| 74LVC1G08GW | VE |
| 74LVC1G08GV | V08 |
| 74LVC1G08GM | VE |
| 74LVC1G08GF | VE |

## 5. Functional diagram

![](images/page_1_image_body_10.jpg)

Fig 1. Logic symbol

![](images/page_1_image_body_12.jpg)

Fig 2. IEC logic symbol

![](images/page_1_image_body_14.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["A"] --> C{"OR Gate"}
  B["B"] --> C
  C --> D["Y"]
```
</details>

Fig 3. Logic diagram

## 6. Pinning information

## 6.1 Pinning

![](images/page_2_image_body_5.jpg)

<details>
<summary>text_image</summary>

74LVC1G08
B 1 VCC
A 2
GND 3 Y
001aab638
</details>

Fig 4. Pin configuration SOT353-1 and SOT753

![](images/page_2_image_body_7.jpg)

<details>
<summary>text_image</summary>

74LVC1G08
B 1 6 VCC
A 2 5 n.c.
GND 3 4 Y
001aab639 Transparent top view
</details>

Fig 5. Pin configuration SOT886

![](images/page_2_image_body_9.jpg)

<details>
<summary>text_image</summary>

74LVC1G08
B 1 6 VCC
A 2 5 n.c.
GND 3 4 Y
001aae978
Transparent top view
</details>

Fig 6. Pin configuration SOT891

## 6.2 Pin description

Table 3. Pin description

<table><tr><td rowspan="2">Symbol</td><td colspan="2">Pin</td><td rowspan="2">Description</td></tr><tr><td>SOT353-1/SOT753</td><td>SOT886/SOT891</td></tr><tr><td>B</td><td>1</td><td>1</td><td>data input</td></tr><tr><td>A</td><td>2</td><td>2</td><td>data input</td></tr><tr><td>GND</td><td>3</td><td>3</td><td>ground (0 V)</td></tr><tr><td>Y</td><td>4</td><td>4</td><td>data output</td></tr><tr><td>n.c.</td><td>-</td><td>5</td><td>not connected</td></tr><tr><td> $V_{CC}$ </td><td>5</td><td>6</td><td>supply voltage</td></tr></table>

## 7. Functional description

Table 4. Function table<sup>[1]</sup>

<table><tr><td colspan="2">Input</td><td>Output</td></tr><tr><td>A</td><td>B</td><td>Y</td></tr><tr><td>L</td><td>L</td><td>L</td></tr><tr><td>L</td><td>H</td><td>L</td></tr><tr><td>H</td><td>L</td><td>L</td></tr><tr><td>H</td><td>H</td><td>H</td></tr></table>

[1] H = HIGH voltage level; L = LOW voltage level

## 8. Limiting values

Table 5. Limiting values

In accordance with the Absolute Maximum Rating System (IEC 60134). Voltages are referenced to GND (ground = 0 V).

<table><tr><td>Symbol</td><td>Parameter</td><td>Conditions</td><td>Min</td><td>Max</td><td>Unit</td></tr><tr><td> $V_{CC}$ </td><td>supply voltage</td><td></td><td>-0.5</td><td>+6.5</td><td>V</td></tr><tr><td> $I_{IK}$ </td><td>input clamping current</td><td> $V_I < 0 \, V$ </td><td>-50</td><td>-</td><td>mA</td></tr><tr><td> $V_I$ </td><td>input voltage</td><td></td><td>[1] -0.5</td><td>+6.5</td><td>V</td></tr><tr><td> $I_{OK}$ </td><td>output clamping current</td><td> $V_O > V_{CC}$  or  $V_O < 0 \, V$ </td><td>-</td><td>±50</td><td>mA</td></tr><tr><td rowspan="2"> $V_O$ </td><td rowspan="2">output voltage</td><td>Active mode</td><td>[1][2] -0.5</td><td> $V_{CC} + 0.5$ </td><td>V</td></tr><tr><td>Power-down mode</td><td>[1][2] -0.5</td><td>+6.5</td><td>V</td></tr><tr><td> $I_O$ </td><td>output current</td><td> $V_O = 0 \, V$  to  $V_{CC}$ </td><td>-</td><td>±50</td><td>mA</td></tr><tr><td> $I_{CC}$ </td><td>quiescent supply current</td><td></td><td>-</td><td>100</td><td>mA</td></tr><tr><td> $I_{GND}$ </td><td>ground current</td><td></td><td>-100</td><td>-</td><td>mA</td></tr><tr><td> $P_{tot}$ </td><td>total power dissipation</td><td> $T_{amb} = -40 \, ^{\circ}C$  to +125 °C</td><td>[3] -</td><td>250</td><td>mW</td></tr><tr><td> $T_{stg}$ </td><td>storage temperature</td><td></td><td>-65</td><td>+150</td><td>°C</td></tr></table>

[1] The input and output voltage ratings may be exceeded if the input and output current ratings are observed.

[2] When $\nabla _ { \mathsf { C C } } = 0   \nabla$ (Power-down mode), the output voltage can be 5.5 V in normal operation.

[3] For TSSOP5 and SC-74A packages: above $8 7 . 5   ^ { \circ } \mathsf { C }$ the value of $\mathsf { P _ { t o t } }$ derates linearly with 4.0 mW/K.

For XSON6 packages: above $4 5   ^ { \circ } \mathbf { C }$ the value of $\mathsf { P _ { t o t } }$ derates linearly with 2.4 mW/K.

## 9. Recommended operating conditions

Table 6. Recommended operating conditions

<table><tr><td>Symbol</td><td>Parameter</td><td>Conditions</td><td>Min</td><td>Typ</td><td>Max</td><td>Unit</td></tr><tr><td> $V_{CC}$ </td><td>supply voltage</td><td></td><td>1.65</td><td>-</td><td>5.5</td><td>V</td></tr><tr><td> $V_I$ </td><td>input voltage</td><td></td><td>0</td><td>-</td><td>5.5</td><td>V</td></tr><tr><td rowspan="2"> $V_O$ </td><td rowspan="2">output voltage</td><td>Active mode</td><td>0</td><td>-</td><td> $V_{CC}$ </td><td>V</td></tr><tr><td> $V_{CC} = 0 \text{ V}; \text{Power-down mode}$ </td><td>0</td><td>-</td><td>5.5</td><td>V</td></tr><tr><td> $T_{amb}$ </td><td>ambient temperature</td><td></td><td>-40</td><td>-</td><td>+125</td><td>°C</td></tr><tr><td rowspan="2"> $\Delta t/\Delta V$ </td><td rowspan="2">input transition rise and fall rate</td><td> $V_{CC} = 1.65 \text{ V to } 2.7 \text{ V}$ </td><td>-</td><td>-</td><td>20</td><td>ns/V</td></tr><tr><td> $V_{CC} = 2.7 \text{ V to } 5.5 \text{ V}$ </td><td>-</td><td>-</td><td>10</td><td>ns/V</td></tr></table>

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

## 10. Static characteristics

Table 7. Static characteristics

At recommended operating conditions. Voltages are referenced to GND (ground = 0 V).

<table><tr><td rowspan="2">Symbol</td><td rowspan="2">Parameter</td><td rowspan="2">Conditions</td><td colspan="3">-40 °C to +85 °C</td><td colspan="2">-40 °C to +125 °C</td><td rowspan="2">Unit</td></tr><tr><td>Min</td><td> $Typ^{[1]}$ </td><td>Max</td><td>Min</td><td>Max</td></tr><tr><td rowspan="4"> $V_{IH}$ </td><td rowspan="4">HIGH-level input voltage</td><td> $V_{CC}= 1.65 V to 1.95 V$ </td><td> $0.65V_{CC}$ </td><td>-</td><td>-</td><td> $0.65V_{CC}$ </td><td>-</td><td>V</td></tr><tr><td> $V_{CC}= 2.3 V to 2.7 V$ </td><td>1.7</td><td>-</td><td>-</td><td>1.7</td><td>-</td><td>V</td></tr><tr><td> $V_{CC}= 2.7 V to 3.6 V$ </td><td>2.0</td><td>-</td><td>-</td><td>2.0</td><td>-</td><td>V</td></tr><tr><td> $V_{CC}= 4.5 V to 5.5 V$ </td><td> $0.7V_{CC}$ </td><td>-</td><td>-</td><td> $0.7V_{CC}$ </td><td>-</td><td>V</td></tr><tr><td rowspan="4"> $V_{IL}$ </td><td rowspan="4">LOW-level input voltage</td><td> $V_{CC}= 1.65 V to 1.95 V$ </td><td>-</td><td>-</td><td> $0.35V_{CC}$ </td><td>-</td><td> $0.35V_{CC}$ </td><td>V</td></tr><tr><td> $V_{CC}= 2.3 V to 2.7 V$ </td><td>-</td><td>-</td><td>0.7</td><td>-</td><td>0.7</td><td>V</td></tr><tr><td> $V_{CC}= 2.7 V to 3.6 V$ </td><td>-</td><td>-</td><td>0.8</td><td>-</td><td>0.8</td><td>V</td></tr><tr><td> $V_{CC}= 4.5 V to 5.5 V$ </td><td>-</td><td>-</td><td> $0.3V_{CC}$ </td><td>-</td><td> $0.3V_{CC}$ </td><td>V</td></tr><tr><td rowspan="7"> $V_{OH}$ </td><td rowspan="7">HIGH-level output voltage</td><td> $V_I= V_{IH} or V_{IL}$ </td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td> $I_O=-100 μA; V_{CC}= 1.65 V to 5.5 V$ </td><td> $V_{CC}-0.1$ </td><td>-</td><td>-</td><td> $V_{CC}-0.1$ </td><td>-</td><td>V</td></tr><tr><td> $I_O=-4 mA; V_{CC}= 1.65 V$ </td><td>1.2</td><td>-</td><td>-</td><td>0.95</td><td>-</td><td>V</td></tr><tr><td> $I_O=-8 mA; V_{CC}= 2.3 V$ </td><td>1.9</td><td>-</td><td>-</td><td>1.7</td><td>-</td><td>V</td></tr><tr><td> $I_O=-12 mA; V_{CC}= 2.7 V$ </td><td>2.2</td><td>-</td><td>-</td><td>1.9</td><td>-</td><td>V</td></tr><tr><td> $I_O=-24 mA; V_{CC}= 3.0 V$ </td><td>2.3</td><td>-</td><td>-</td><td>2.0</td><td>-</td><td>V</td></tr><tr><td> $I_O=-32 mA; V_{CC}= 4.5 V$ </td><td>3.8</td><td>-</td><td>-</td><td>3.4</td><td>-</td><td>V</td></tr><tr><td rowspan="7"> $V_{OL}$ </td><td rowspan="7">LOW-level output voltage</td><td> $V_I= V_{IH} or V_{IL}$ </td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td> $I_O= 100 μA; V_{CC}= 1.65 V to 5.5 V$ </td><td>-</td><td>-</td><td>0.10</td><td>-</td><td>0.10</td><td>V</td></tr><tr><td> $I_O= 4 mA; V_{CC}= 1.65 V$ </td><td>-</td><td>-</td><td>0.45</td><td>-</td><td>0.70</td><td>V</td></tr><tr><td> $I_O= 8 mA; V_{CC}= 2.3 V$ </td><td>-</td><td>-</td><td>0.30</td><td>-</td><td>0.45</td><td>V</td></tr><tr><td> $I_O= 12 mA; V_{CC}= 2.7 V$ </td><td>-</td><td>-</td><td>0.40</td><td>-</td><td>0.60</td><td>V</td></tr><tr><td> $I_O= 24 mA; V_{CC}= 3.0 V$ </td><td>-</td><td>-</td><td>0.55</td><td>-</td><td>0.80</td><td>V</td></tr><tr><td> $I_O= 32 mA; V_{CC}= 4.5 V$ </td><td>-</td><td>-</td><td>0.55</td><td>-</td><td>0.80</td><td>V</td></tr><tr><td> $I_I$ </td><td>input leakage current</td><td> $V_I= 5.5 V or GND; V_{CC}= 0 V to 5.5 V$ </td><td>-</td><td>±0.1</td><td>±5</td><td>-</td><td>±100</td><td>μA</td></tr><tr><td> $I_{OFF}$ </td><td>power-off leakage current</td><td> $V_{CC}= 0 V; V_I or V_O= 5.5 V$ </td><td>-</td><td>±0.1</td><td>±10</td><td>-</td><td>±200</td><td>μA</td></tr><tr><td> $I_{CC}$ </td><td>supply current</td><td> $V_I= 5.5 V or GND; I_O= 0 A; V_{CC}= 1.65 V to 5.5 V$ </td><td>-</td><td>0.1</td><td>10</td><td>-</td><td>200</td><td>μA</td></tr><tr><td> $\Delta I_{CC}$ </td><td>additional supply current</td><td>per pin;  $V_{CC}= 2.3 V to 5.5 V; V_I= V_{CC}- 0.6 V; I_O= 0 A$ </td><td>-</td><td>5</td><td>500</td><td>-</td><td>5000</td><td>μA</td></tr><tr><td> $C_I$ </td><td>input capacitance</td><td> $V_{CC}= 3.3 V; V_I=GND to V_{CC}$ </td><td>-</td><td>5</td><td>-</td><td>-</td><td>-</td><td>pF</td></tr></table>

[1] All typical values are measured at $\mathsf { V _ { C C } = 3 . 3 \; V \; a n d \; T _ { a m b } = 2 5 \; ^ { \circ } C . }$

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

## 11. Dynamic characteristics

Table 8. Dynamic characteristics

Voltages are referenced to GND (ground = 0 V); for load circuit see Figure 8.

<table><tr><td rowspan="2">Symbol</td><td rowspan="2">Parameter</td><td rowspan="2">Conditions</td><td colspan="3">-40 °C to +85 °C</td><td colspan="2">-40 °C to +125 °C</td><td rowspan="2">Unit</td></tr><tr><td>Min</td><td> $Typ^{[1]}$ </td><td>Max</td><td>Min</td><td>Max</td></tr><tr><td rowspan="6"> $t_{pd}$ </td><td rowspan="6">propagation delay</td><td>A, B to Y; see Figure 7 [2]</td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td> $V_{CC}=1.65 V to 1.95 V$ </td><td>1.0</td><td>3.4</td><td>8.0</td><td>1.0</td><td>10.5</td><td>ns</td></tr><tr><td> $V_{CC}=2.3 V to 2.7 V$ </td><td>0.5</td><td>2.2</td><td>5.5</td><td>0.5</td><td>7.0</td><td>ns</td></tr><tr><td> $V_{CC}=2.7 V$ </td><td>0.5</td><td>2.5</td><td>5.5</td><td>0.5</td><td>7.0</td><td>ns</td></tr><tr><td> $V_{CC}=3.0 V to 3.6 V$ </td><td>0.5</td><td>2.1</td><td>4.5</td><td>0.5</td><td>6.0</td><td>ns</td></tr><tr><td> $V_{CC}=4.5 V to 5.5 V$ </td><td>0.5</td><td>1.7</td><td>4.0</td><td>0.5</td><td>5.5</td><td>ns</td></tr><tr><td> $C_{PD}$ </td><td>power dissipation capacitance</td><td> $V_I=GND to V_{CC}; V_{CC}=3.3 V$  [3]</td><td>-</td><td>16</td><td>-</td><td>-</td><td>-</td><td>pF</td></tr></table>

[1] Typical values are measured at $\mathsf{T}_{\mathsf{amb}} = 25 ^{\circ}\mathsf{C}$ and V<sub>CC</sub> = 1.8 V, 2.5 V, 2.7 V, 3.3 V and 5.0 V respectively.

[2] $\mathbf { t _ { p d } }$ is the same as $\mathsf { t } _ { \mathsf { P L Z } }$ and $\mathsf { t _ { P Z L } }$

[3] $\mathbf { C } _ { \mathsf { P D } }$ is used to determine the dynamic power dissipation $\mathsf { ( P _ { D } }$ in µW).

$$
\mathrm{P} _ {\mathrm{D}} = \mathrm{C} _ {\mathrm{PD}} \times \mathrm{V} _ {\mathrm{CC}} ^ {2} \times \mathrm{f} _ {\mathrm{i}} \times \mathrm{N} + \Sigma (\mathrm{C} _ {\mathrm{L}} \times \mathrm{V} _ {\mathrm{CC}} ^ {2} \times \mathrm{f} _ {\mathrm{o}}) \text {where:}
$$

$$
\mathrm{f} _ {\mathrm{i}} = \text {input frequency in MHz};
$$

$$
\mathrm{f} _ {\mathrm{o}} = \text {output frequency in MHz};
$$

$$
\mathrm{C} _ {\mathrm{L}} = \text {output load capacitance in pF};
$$

$$
\mathrm{V} _ {\mathrm{CC}} = \text {supply voltage in V};
$$

$$
\mathrm{N} = \text {number of inputs switching};
$$

$$
\Sigma (\mathsf {C} _ {\mathrm{L}} \times \mathsf {V} _ {\mathrm{CC}} ^ {2} \times \mathsf {f} _ {0}) = \text {sum of outputs}.
$$

## 12. AC waveforms

![](images/page_5_image_body_19.jpg)

<details>
<summary>text_image</summary>

A, B input
V_I
GND
t_PHL
t_PLH
Y output
V_OH
V_M
V_OL
mna614
</details>

Measurement points are given in Table 9.

$\nabla _ { \mathsf { O L } }$ and $\mathsf { V _ { O H } }$ are typical output voltage levels that occur with the output load.

Fig 7. The input A, B to output Y propagation delays

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

Table 9. Measurement points

| Supply voltage | Input | Output |
| --- | --- | --- |
| $V_{CC}$ | $V_M$ | $V_M$ |
| 1.65 V to 1.95 V | 0.5$V_{CC}$ | 0.5$V_{CC}$ |
| 2.3 V to 2.7 V | 0.5$V_{CC}$ | 0.5$V_{CC}$ |
| 2.7 V | 1.5 V | 1.5 V |
| 3.0 V to 3.6 V | 1.5 V | 1.5 V |
| 4.5 V to 5.5 V | 0.5$V_{CC}$ | 0.5$V_{CC}$ |

![](images/page_6_image_body_5.jpg)

<details>
<summary>text_image</summary>

G
VI
RT
VCC
DUT
VO
CL
VL
VEXT
RL
RL
mna616
</details>

Test data is given in <u>Table 10</u>.

Definitions for test circuit:

R<sub>L</sub> = Load resistance.

$\mathbb { C } _ { \mathsf { L } } =$ Load capacitance including jig and probe capacitance.

$\mathsf { R } _ { \mathsf { T } } =$ Termination resistance should be equal to the output impedance $Z _ { 0 }$ of the pulse generator.

$\mathsf { V } _ { \mathsf { E X T } }$ = External voltage for measuring switching times.

Fig 8. Load circuitry for switching times

Table 10. Test data

<table><tr><td>Supply voltage</td><td colspan="2">Input</td><td colspan="2">Load</td><td> $V_{EXT}$ </td></tr><tr><td> $V_{CC}$ </td><td> $V_I$ </td><td> $t_r = t_f$ </td><td> $C_L$ </td><td> $R_L$ </td><td> $t_{PLH}, t_{PHL}$ </td></tr><tr><td>1.65 V to 1.95 V</td><td> $V_{CC}$ </td><td>≤ 2.0 ns</td><td>30 pF</td><td>1 kΩ</td><td>open</td></tr><tr><td>2.3 V to 2.7 V</td><td> $V_{CC}$ </td><td>≤ 2.0 ns</td><td>30 pF</td><td>500 Ω</td><td>open</td></tr><tr><td>2.7 V</td><td>2.7 V</td><td>≤ 2.5 ns</td><td>50 pF</td><td>500 Ω</td><td>open</td></tr><tr><td>3.0 V to 3.6 V</td><td>2.7 V</td><td>≤ 2.5 ns</td><td>50 pF</td><td>500 Ω</td><td>open</td></tr><tr><td>4.5 V to 5.5 V</td><td> $V_{CC}$ </td><td>≤ 2.5 ns</td><td>50 pF</td><td>500 Ω</td><td>open</td></tr></table>

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

## 13. Package outline

**TSSOP5: plastic thin shrink small outline package; 5 leads; body width 1.25 mm**

**SOT353-1**

![](images/page_7_image_body_6.jpg)

<details>
<summary>text_image</summary>

D
y
</details>

![](images/page_7_image_body_7.jpg)

<details>
<summary>text_image</summary>

E
A
X
C
HE
≡ v Ⓜ A
</details>

![](images/page_7_image_body_8.jpg)

<details>
<summary>text_image</summary>

Z
5
4
1
3
e
bp
⊕ w Ⓗ
e₁
</details>

![](images/page_7_image_body_9.jpg)

<details>
<summary>text_image</summary>

A₂
A₁
(A₃)
θ
Lₚ
L
detail X
</details>

![](images/page_7_image_body_10.jpg)

DIMENSIONS (mm are the original dimensions)

| UNIT | A max. | $A_1$ | $A_2$ | $A_3$ | $b_p$ | c | $D^{(1)}$ | $E^{(1)}$ | e | $e_1$ | $H_E$ | L | $L_p$ | v | w | y | $Z^{(1)}$ | θ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mm | 1.1 | 0.10 | 1.00.8 | 0.15 | 0.300.15 | 0.250.08 | 2.251.85 | 1.351.15 | 0.65 | 1.3 | 2.252.0 | 0.425 | 0.460.21 | 0.3 | 0.1 | 0.1 | 0.600.15 | 7°0° |

Note

1. Plastic or metal protrusions of 0.15 mm maximum per side are not included.

<table><tr><td rowspan="2">OUTLINE VERSION</td><td colspan="4">REFERENCES</td><td rowspan="2">EUROPEAN PROJECTION</td><td rowspan="2">ISSUE DATE</td></tr><tr><td>IEC</td><td>JEDEC</td><td>JEITA</td><td></td></tr><tr><td>SOT353-1</td><td></td><td>MO-203</td><td>SC-88A</td><td></td><td></td><td>00-09-0103-02-19</td></tr></table>

Fig 9. Package outline SOT353-1 (TSSOP5)

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

## Plastic surface-mounted package; 5 leads

## SOT753

![](images/page_8_image_body_5.jpg)

<details>
<summary>text_image</summary>

D
B
y
</details>

![](images/page_8_image_body_6.jpg)

<details>
<summary>text_image</summary>

E
A
X
H_E
≡ v Ⓜ A
</details>

![](images/page_8_image_body_7.jpg)

<details>
<summary>text_image</summary>

5
4
1
2
3
e
bp
⊕ w Ⓔ B
</details>

![](images/page_8_image_body_8.jpg)

<details>
<summary>text_image</summary>

A
A₁
Q
c
Lₚ
detail X
</details>

![](images/page_8_image_body_9.jpg)

DIMENSIONS (mm are the original dimensions)

| UNIT | A | $A_1$ | bp | c | D | E | e | $H_E$ | $L_p$ | Q | v | w | y |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mm | 1.10.9 | 0.1000.013 | 0.400.25 | 0.260.10 | 3.12.7 | 1.71.3 | 0.95 | 3.02.5 | 0.60.2 | 0.330.23 | 0.2 | 0.2 | 0.1 |

<table><tr><td rowspan="2">OUTLINE VERSION</td><td colspan="4">REFERENCES</td><td rowspan="2">EUROPEAN PROJECTION</td><td rowspan="2">ISSUE DATE</td></tr><tr><td>IEC</td><td>JEDEC</td><td>JEITA</td><td></td></tr><tr><td>SOT753</td><td></td><td></td><td>SC-74A</td><td></td><td></td><td>02-04-1606-03-16</td></tr></table>

Fig 10. Package outline SOT753 (SC-74A)

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

**XSON6: plastic extremely thin small outline package; no leads; 6 terminals; body 1 x 1.45 x 0.5 mm**

**SOT886**

![](images/page_9_image_body_5.jpg)

<details>
<summary>text_image</summary>

1
2
3
L1
L
e
6
5
4
e1
e1
b
</details>

![](images/page_9_image_body_6.jpg)

<details>
<summary>text_image</summary>

4×
(2)
</details>

![](images/page_9_image_body_7.jpg)

<details>
<summary>text_image</summary>

6×
(2)
A
A₁
</details>

![](images/page_9_image_body_8.jpg)

<details>
<summary>text_image</summary>

D
E
terminal 1
index area
0	1	2 mm
scale
</details>

DIMENSIONS (mm are the original dimensions)

| UNIT | $A^{(1)}$max | $A_1$max | b | D | E | e | $e_1$ | L | $L_1$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mm | 0.5 | 0.04 | 0.250.17 | 1.51.4 | 1.050.95 | 0.6 | 0.5 | 0.350.27 | 0.400.32 |

## Notes

1. Including plating thickness.
2. Can be visible in some manufacturing processes.

<table><tr><td rowspan="2">OUTLINE VERSION</td><td colspan="4">REFERENCES</td><td rowspan="2">EUROPEAN PROJECTION</td><td rowspan="2">ISSUE DATE</td></tr><tr><td>IEC</td><td>JEDEC</td><td>JEITA</td><td></td></tr><tr><td>SOT886</td><td></td><td>MO-252</td><td></td><td></td><td></td><td>-04-07-1504-07-22</td></tr></table>

Fig 11. Package outline SOT886 (XSON6)

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

**XSON6: plastic extremely thin small outline package; no leads; 6 terminals; body 1 x 1 x 0.5 mm**

**SOT891**

![](images/page_10_image_body_5.jpg)

<details>
<summary>text_image</summary>

1
2
3
L
L₁
e
6
5
4
e₁
e₁
</details>

![](images/page_10_image_body_6.jpg)

<details>
<summary>text_image</summary>

4×
(1)
</details>

![](images/page_10_image_body_7.jpg)

<details>
<summary>text_image</summary>

6×
(1)
A
A₁
</details>

![](images/page_10_image_body_8.jpg)

<details>
<summary>text_image</summary>

D
E
terminal 1
index area
0
1
2 mm
scale
</details>

DIMENSIONS (mm are the original dimensions)

| UNIT | A max | $A_1$max | b | D | E | e | $e_1$ | L | $L_1$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mm | 0.5 | 0.04 | 0.200.12 | 1.050.95 | 1.050.95 | 0.55 | 0.35 | 0.350.27 | 0.400.32 |

Note

1. Can be visible in some manufacturing processes.

<table><tr><td rowspan="2">OUTLINE VERSION</td><td colspan="4">REFERENCES</td><td rowspan="2">EUROPEAN PROJECTION</td><td rowspan="2">ISSUE DATE</td></tr><tr><td>IEC</td><td>JEDEC</td><td>JEITA</td><td></td></tr><tr><td>SOT891</td><td></td><td></td><td></td><td></td><td></td><td>-05-04-0607-05-15</td></tr></table>

Fig 12. Package outline SOT891 (XSON6)

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

## 14. Abbreviations

Table 11. Abbreviations

| Acronym | Description |
| --- | --- |
| CMOS | Complementary Metal Oxide Semiconductor |
| DUT | Device Under Test |
| ESD | ElectroStatic Discharge |
| HBM | Human Body Model |
| MM | Machine Model |
| TTL | Transistor-Transistor Logic |

## 15. Revision history

Table 12. Revision history

<table><tr><td>Document ID</td><td>Release date</td><td>Data sheet status</td><td>Change notice</td><td>Supersedes</td></tr><tr><td>74LVC1G08_7</td><td>20070717</td><td>Product data sheet</td><td>-</td><td>74LVC1G08_6</td></tr><tr><td>Modifications:</td><td colspan="4">The format of this data sheet has been redesigned to comply with the new identity guidelines of NXP Semiconductors.Legal texts have been adapted to the new company name where appropriate.Section 10 “Static characteristics”:Changed: Conditions for input leakage current and supply current.New package outline drawing for XSON6/SOT891.</td></tr><tr><td>74LVC1G08_6</td><td>20060619</td><td>Product data sheet</td><td>-</td><td>74LVC1G08_5</td></tr><tr><td>74LVC1G08_5</td><td>20040915</td><td>Product specification</td><td>-</td><td>74LVC1G08_4</td></tr><tr><td>74LVC1G08_4</td><td>20021002</td><td>Product specification</td><td>-</td><td>74LVC1G08_3</td></tr><tr><td>74LVC1G08_3</td><td>20020517</td><td>Product specification</td><td>-</td><td>74LVC1G08_2</td></tr><tr><td>74LVC1G08_2</td><td>20010406</td><td>Product specification</td><td>-</td><td>74LVC1G08_1</td></tr><tr><td>74LVC1G08_1</td><td>20001121</td><td>Product specification</td><td>-</td><td>-</td></tr></table>

## 16. Legal information

## 16.1 Data sheet status

| Document status[1][2] | Product status[3] | Definition |
| --- | --- | --- |
| Objective [short] data sheet | Development | This document contains data from the objective specification for product development. |
| Preliminary [short] data sheet | Qualification | This document contains data from the preliminary specification. |
| Product [short] data sheet | Production | This document contains the product specification. |

[1] Please consult the most recently issued document before initiating or completing a design.

[2] The term ‘short data sheet’ is explained in section “Definitions”.

[3] The product status of device(s) described in this document may have changed since this document was published and may differ in case of multiple devices. The latest product status information is available on the Internet at URL [http://www.nxp.com](http://www.nxp.com).

## 16.2 Definitions

**Draft —** The document is a draft version only. The content is still under internal review and subject to formal approval, which may result in modifications or additions. NXP Semiconductors does not give any representations or warranties as to the accuracy or completeness of information included herein and shall have no liability for the consequences of use of such information.

**Short data sheet —** A short data sheet is an extract from a full data sheet with the same product type number(s) and title. A short data sheet is intended for quick reference only and should not be relied upon to contain detailed and full information. For detailed and full information see the relevant full data sheet, which is available on request via the local NXP Semiconductors sales office. In case of any inconsistency or conflict with the short data sheet, the full data sheet shall prevail.

## 16.3 Disclaimers

**General —** Information in this document is believed to be accurate and reliable. However, NXP Semiconductors does not give any representations or warranties, expressed or implied, as to the accuracy or completeness of such information and shall have no liability for the consequences of use of such information.

**Right to make changes —** NXP Semiconductors reserves the right to make changes to information published in this document, including without limitation specifications and product descriptions, at any time and without notice. This document supersedes and replaces all information supplied prior to the publication hereof.

**Suitability for use —** NXP Semiconductors products are not designed, authorized or warranted to be suitable for use in medical, military, aircraft, space or life support equipment, nor in applications where failure or

malfunction of a NXP Semiconductors product can reasonably be expected to result in personal injury, death or severe property or environmental damage. NXP Semiconductors accepts no liability for inclusion and/or use of NXP Semiconductors products in such equipment or applications and therefore such inclusion and/or use is at the customer’s own risk.

**Applications —** Applications that are described herein for any of these products are for illustrative purposes only. NXP Semiconductors makes no representation or warranty that such applications will be suitable for the specified use without further testing or modification.

**Limiting values —** Stress above one or more limiting values (as defined in the Absolute Maximum Ratings System of IEC 60134) may cause permanent damage to the device. Limiting values are stress ratings only and operation of the device at these or any other conditions above those given in the Characteristics sections of this document is not implied. Exposure to limiting values for extended periods may affect device reliability.

**Terms and conditions of sale —** NXP Semiconductors products are sold subject to the general terms and conditions of commercial sale, as published at [http://www.nxp.com/profile/terms](http://www.nxp.com/profile/terms), including those pertaining to warranty, intellectual property rights infringement and limitation of liability, unless explicitly otherwise agreed to in writing by NXP Semiconductors. In case of any inconsistency or conflict between information in this document and such terms and conditions, the latter will prevail.

**No offer to sell or license —** Nothing in this document may be interpreted or construed as an offer to sell products that is open for acceptance or the grant, conveyance or implication of any license under any copyrights, patents or other industrial or intellectual property rights.

## 16.4 Trademarks

Notice: All referenced brands, product names, service names and trademarks are the property of their respective owners.

## 17. Contact information

For additional information, please visit: <strong><u>http://www.nxp.com</u></strong>

For sales office addresses, send an email to: <strong><u>salesaddresses@nxp.com</u></strong>

74LVC1G08\_7

© NXP B.V. 2007. All rights reserved.

## 18. Contents

1 **General description . . . . . . . . . . . . . . . . . . . . . . 1**
2 Features . . . . . . . . . . . . . . . . . . . . 1
3 Ordering information . . . . . . . . . . . 2
4 Marking . . . . . . . . . . . . . . . . . 2
5 Functional diagram . . . . . . . . .
6 Pinning information . . . . . . . . . . 3
6.1 Pinning . . .
6.2 Pin description . 3
7 Functional description . . . . . .
8 Limiting values . . . . . . . . . . . 4
9 **Recommended operating conditions. . . . . . . . 4**
**10** Static characteristics. . . . .
**11** Dynamic characteristics . . . . .
**12** AC waveforms . . . . .
**13** Package outline . . . . . . . . . . . 8
**14** Abbreviations . . . . . . . . . . . . . . 12
**15** Revision history . . . . . . . . . . . . 12
**16** Legal information . . . . . . . . . . 13
16.1 Data sheet status . . . 13
16.2 Definitions . . . . . . . 13
16.3 Disclaimers . . . . . 13
16.4 Trademarks . . . . 13
**17** Contact information . . . . . . . .
**18** Contents . . . . . . . . . . . . . . . . . . . 14

Please be aware that important notices concerning this document and the product(s) described herein, have been included in section ‘Legal information’.

founded by

PHILIPS

**© NXP B.V. 2007.**

For more information, please visit: http://www.nxp.com

For sales office addresses, please send an email to: salesaddresses@nxp.com

**All rights reserved.**

**Date of release: 17 July 2007**

**Document identifier: 74LVC1G08\_7**