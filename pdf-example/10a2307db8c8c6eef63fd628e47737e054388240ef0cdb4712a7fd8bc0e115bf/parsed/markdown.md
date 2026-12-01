# TPS7A84A 3-A, High-Accuracy (0.75%), Low-Noise (4.4-µV<sub>RMS</sub>) LDO Regulator

## 1 Features

• Low dropout: 180 mV (maximum) at 3 A with BIAS
• 0.75% (maximum) accuracy over line, load, and temperature with BIAS
• Output voltage noise: 4.4 µV<sub>RMS</sub>
• Input voltage range:
– Without BIAS: 1.4 V to 6.5 V
– With BIAS: 1.1 V to 6.5 V

• TPS7A8400A output voltage range:

– Adjustable operation: 0.8 V to 5.15 V
– ANY-OUT™ operation: 0.8 V to 3.95 V

• TPS7A8401A output voltage range:

– Adjustable operation: 0.5 V to 5.15 V
– ANY-OUT™ operation: 0.5 V to 2.075 V

• Power-supply ripple rejection:

– 40 dB at 500 kHz

• Excellent load transient response

• Adjustable soft-start in-rush control

Open-drain power-good (PG) output

## 2 Applications

[Macro remote radio units (RRU)](http://www.ti.com/solution/macro-remote-radio-unit-rru)
[Outdoor backhaul units](http://www.ti.com/solution/outdoor-backhaul-unit)
[Active antenna system mMIMO (AAS)](http://www.ti.com/solution/active-antenna-system-mmimo-aas)
• [Ultrasound scanners](http://www.ti.com/solution/ultrasound-scanner)
[Lab and field instrumentation](http://www.ti.com/solution/lab-field-instrumentation)
• [Sensor, imaging, and radar](http://www.ti.com/solution/radar)

![](images/page_0_image_body_35.jpg)

<details>
<summary>text_image</summary>

Bias
Supply
CBIAS
1.2 VIN
CIN
IN
EN
NR/SS
TPS7A8400(01)A
1.6 V (0.8 V)
800 mV(400 mV)
400 mV (200 mV)
200 mV (100 mV)
100 mV (50 mV)
50 mV (25 mV)
GND
PG
RPG
OUT
SNS
FB
CFF
ANYOUT
Used to set
voltage
TPS7A8400A: 0.9 VOUT
TPS7A8401A: 0.55 VOUT
To Digital
Load
</details>

Typical Application Circuit

## 3 Description

The TPS7A84A is a low-noise, low-dropout linear regulator (LDO) capable of sourcing 3 A with only 180-mV of maximum dropout. The device is offered in two output voltage ranges. The TPS7A8400A output voltage is pin-programmable from 0.8 V to 3.95 V, with a 50-mV resolution, and adjustable from 0.8 V to 5.15 V using an external resistor divider. The TPS7A8401A output voltage is pin-programmable from 0.5 V to 2.075 V, with a 25-mV resolution, and adjustable from 0.5 V to 5.15 V using an external resistor divider.

The combination of low-noise, high-PSRR, and high output-current capability makes the TPS7A84A ideal to power noise-sensitive components such as those found in high-speed communications, video, medical, or test and measurement applications. The high performance of the TPS7A84A limits power-supplygenerated phase noise and clock jitter, making this device ideal for powering high-performance serializer and deserializer (SerDes), analog-to-digital converters (ADCs), digital-to-analog converters (DACs), and RF components. Specifically, RF amplifiers benefit from the high-performance and

> 5-V output capability of the device.

For digital loads [such as application-specific integrated circuits (ASICs), field-programmable gate arrays (FPGAs), and digital signal processors (DSPs)] requiring low-input voltage, low-output (LILO) voltage operation, the exceptional accuracy (0.75% over line, load, and temperature), remote sensing, excellent transient performance, and soft-start capabilities of the TPS7A84A ensure optimal system performance.

The versatility of the TPS7A84A makes the device a component of choice for many demanding applications.

Device Information (1)

| PART NUMBER | PACKAGE | BODY SIZE (NOM) |
| --- | --- | --- |
| TPS7A84A | VQFN (20) | 3.50 mm × 3.50 mm |

(1) For all available packages, see the orderable addendum at the end of the data sheet.

![](images/page_0_image_body_46.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  Input["Input Supply"] --> In["IN"]
  In --> PG["PG"]
  PG --> VCC["VCC\nEN\nIQ Modulators"]
  PG --> Out["OUT"]
  Out --> VCC
  VCC --> IQ["IQ Demodulators"]
  IQ --> TRF372017["TRF372017\nTRF3722"]
  IQ --> TRF371125["TRF371125\nTRF371135"]
```
</details>

Typical Application Diagram

## Table of Contents

**1 Features**....
**2 Applications**...... . 1
**3 Description**.......
**4 Revision History**.... . 2
**5 Pin Configuration and Functions**.... .. 3
**6 Specifications**.... 4
6.1 Absolute Maximum Ratings .. 4
6.2 ESD Ratings ... 4
6.3 Recommended Operating Conditions ........... .......... .5
6.4 Thermal Information . 5
6.5 Electrical Characteristics: General . 6
6.6 Electrical Characteristics: TPS7A8400A .................... 7
6.7 Electrical Characteristics: TPS7A8401A . 8
6.8 Typical Characteristics: TPS7A8400A.. 9
6.9 Typical Characteristics: TPS7A8401A...................... 16
**7 Detailed Description**... ... 24
7.1 Overview...... .. 24
7.2 Functional Block Diagrams... .. 24

7.3 Feature Description.... ...26
7.4 Device Functional Modes... ..29

**8 Application and Implementation**...........

8.1 Application Information... .. 30
8.2 Typical Applications... 49

**9 Power Supply Recommendations**......... ...............50

**10 Layout**.......... ... 51

10.1 Layout Guidelines... .. 51
10.2 Layout Example....... .. 51

**11 Device and Documentation Support**.......................... 52

11.1 Device Support... ..52
11.2 Documentation Support... . 52
11.3 Receiving Notification of Documentation Updates.. 52
11.4 Support Resources... . 52
11.5 Trademarks.... 52
11.6 Electrostatic Discharge Caution..... 52
11.7 Glossary...... . 53

## 4 Revision History

NOTE: Page numbers for previous revisions may differ from page numbers in the current version.

## Changes from Revision B (June 2020) to Revision C (December 2020) Page

• Updated the numbering format for tables and figures throughout the document....
• Changed TPS7A8401A from preview to production data....
• Changed noise plots....... ... 16

## Changes from Revision A (April 2020) to Revision B (June 2020) Page

• Changed status of TPS7A8401A from advanced information to production data..........
• changed pin function allocation of TPS7A8401A to match pinout...... 3
• Changed PSRR vs Frequency and C<sub>OUT</sub> figure condition statement.... 9
• Added Typical Characteristics: TPS7A8401A section.... .. 16

## Changes from Revision \* (April 2017) to Revision A (April 2020) Page

• Added TPS7A8401A to document ....
• Deleted low thermal resistance bullet from Features section.....
• Changed Applications section .....
• Added with a 50-mV resolution to discussion of TPS7A8400A in Description section............... ............... 1
• Added TPS7A8401A to Pin Configurations and Functions section.... 3
• Added Recommended Feedback-Resistor Values (TPS7A8401A) table.... .. 30
Added ADDITIVE OUTPUT VOLTAGE LEVEL (TPS7A8401A) column to ANY-OUT Programmable Output Voltage (RGR Package) table........ .....31
• Added TPS7A8401A User-Configurable Output Voltage Settings table... ... 31
Changed RGR Package to TPS7A8400A in title of ANY-OUT Programmable Output Voltage With 800 mV Tied to SNS (TPS7A8400A) table..... . 36
• Changed Current Sharing section ..... ... 36

## 5 Pin Configuration and Functions

![](images/page_2_image_body_7.jpg)

<details>
<summary>text_image</summary>

OUT OUT GND IN IN
20 19 18 17 16
OUT 1 15 IN
SNS 2 14 EN
FB 3 13 NR/SS
PG 4 12 BIAS
50mV 5 11 1.6V
Thermal Pad
6 7 8 9 10
100mV 200mV GND 400mV 800mV
</details>

![](images/page_2_image_body_8.jpg)

<details>
<summary>text_image</summary>

OUT OUT GND IN IN
20 19 18 17 16
OUT 1 15 IN
SNS 2 14 EN
FB 3 13 NR/SS
PG 4 12 BIAS
25mV 5 11 800mV
Thermal Pad
6 7 8 9 10
50mV 100mV GND 200mV 400mV
</details>

Figure 5-2. RGR Package (TPS7A8401A), 20-Pin VQFN, Top View

Figure 5-1. RGR Package (TPS7A8400A), 20-Pin VQFN, Top View

Table 5-1. Pin Functions

<table><tr><td>PIN</td><td>TPS7A8400A</td><td>TPS7A8401A</td><td>I/O</td><td>DESCRIPTION</td></tr><tr><td>25mV</td><td>—</td><td>5</td><td rowspan="7">I</td><td rowspan="7">ANY-OUT voltage setting pins. These pins connect to an internal feedback network. Connect these pins to ground, SNS, or leave floating. Connecting these pins to ground increases the output voltage, whereas connecting these pins to SNS increases the resolution of the ANY-OUT network but decreases the range of the network; multiple pins may be simultaneously connected to GND or SNS to select the desired output voltage. Leave these pins floating (open) when not in use. See the ANY-OUT Programmable Output Voltage section for additional details.</td></tr><tr><td>50mV</td><td>5</td><td>6</td></tr><tr><td>100mV</td><td>6</td><td>7</td></tr><tr><td>200mV</td><td>7</td><td>9</td></tr><tr><td>400mV</td><td>9</td><td>10</td></tr><tr><td>800mV</td><td>10</td><td>11</td></tr><tr><td>1.6V</td><td>11</td><td>—</td></tr><tr><td>BIAS</td><td>12</td><td>12</td><td>I</td><td>BIAS supply voltage. This pin enables the use of low-input voltage, low-output (LILO) voltage conditions (that is,  $V_{IN} = 1.2 \text{ V}, V_{OUT} = 1 \text{ V}$ ) to reduce power dissipation across the die. The use of a BIAS voltage improves dc and ac performance for  $V_{IN} \leq 2.2 \text{ V}$ . A 1- $\mu\text{F}$  capacitor (0.47- $\mu\text{F}$  capacitance) or larger must be connected between this pin and ground. If not used, this pin must be left floating or tied to ground.</td></tr><tr><td>EN</td><td>14</td><td>14</td><td>I</td><td>Enable pin. Driving this pin to logic high enables the device; driving this pin to logic low disables the device. If enable functionality is not required, this pin must be connected to IN or BIAS.</td></tr><tr><td>FB</td><td>3</td><td>3</td><td>I</td><td>Feedback pin connected to the error amplifier. Although not required, TI recommends a 10-nF feed-forward capacitor from FB to OUT (as close to the device as possible) to maximize ac performance. The use of a feed-forward capacitor may disrupt Power-Good (PG) functionality. See the ANY-OUT Programmable Output Voltage and Adjustable Operation sections for more details.</td></tr><tr><td>GND</td><td>8, 18</td><td>8, 18</td><td>—</td><td>Ground pin. These pins must be connected to ground, the thermal pad, and each other with a low-impedance connection.</td></tr><tr><td>IN</td><td>15-17</td><td>15-17</td><td>I</td><td>Input supply voltage pin. A 10- $\mu\text{F}$  or larger ceramic capacitor (5  $\mu\text{F}$  of capacitance or greater) from IN to ground is required to reduce the impedance of the input supply. Place the input capacitor as close as possible to the input. See the Input and Output Capacitor Requirements section for more details.</td></tr><tr><td>NR/SS</td><td>13</td><td>13</td><td>—</td><td>Noise-reduction and soft-start pin. Connecting an external capacitor between this pin and ground reduces reference voltage noise and also enables the soft-start function. Although not required, TI recommends a 10-nF or larger capacitor be connected from NR/SS to GND (as close as possible to the pin) to maximize ac performance. See the Input and Output Capacitor Requirements section for more details.</td></tr><tr><td>OUT</td><td>1, 19, 20</td><td>1, 19, 20</td><td>O</td><td>Regulated output pin. A 47-μF or larger ceramic capacitor (25 μF of capacitance or greater) from OUT to ground is required for stability and must be placed as close as possible to the output. Minimize the impedance from the OUT pin to the load. See the Input and Output Capacitor Requirements sections for more details.</td></tr><tr><td>PG</td><td>4</td><td>4</td><td>O</td><td>Active-high, PG pin. An open-drain output indicates when the output voltage reaches  $V_{IT(PG)}$  of the target. The use of a feed-forward capacitor may disrupt PG functionality. See the Input and Output Capacitor Requirements sections for more details.</td></tr><tr><td>SNS</td><td>2</td><td>2</td><td>I</td><td>Output voltage sense input pin. This pin connects the internal R1 resistor to the output. Connect this pin to the load side of the output trace only if the ANY-OUT feature is used. If the ANY-OUT feature is not used, leave this pin floating. See the ANY-OUT Programmable Output Voltage and Adjustable Operation sections for more details.</td></tr><tr><td colspan="3">Thermal pad</td><td>—</td><td>Connect the thermal pad to a large-area ground plane. The thermal pad is internally connected to GND.</td></tr></table>

## 6 Specifications

## 6.1 Absolute Maximum Ratings

over junction temperature range (unless otherwise noted)(<sup>1</sup>)

<table><tr><td colspan="2"></td><td>MIN</td><td>MAX</td><td>UNIT</td></tr><tr><td rowspan="5">Voltage</td><td>IN, BIAS, PG, EN</td><td>-0.3</td><td>7.0</td><td>V</td></tr><tr><td>IN, BIAS, PG, EN (5% duty cycle, pulse duration = 200 μs)</td><td>-0.3</td><td>7.5</td><td>V</td></tr><tr><td>SNS, OUT</td><td>-0.3</td><td> $V_{IN} + 0.3^{(2)}$ </td><td>V</td></tr><tr><td>NR/SS, FB</td><td>-0.3</td><td>3.6</td><td>V</td></tr><tr><td>50mV, 100mV, 200mV, 400mV, 800mV, 1.6V</td><td>-0.3</td><td> $V_{OUT} + 0.3$ </td><td>V</td></tr><tr><td rowspan="2">Current</td><td>OUT</td><td>Internally limited</td><td>Internally limited</td><td>A</td></tr><tr><td>PG (sink current into device)</td><td></td><td>5</td><td>mA</td></tr><tr><td rowspan="2">Temperature</td><td>Operating junction,  $T_J$ </td><td>-55</td><td>150</td><td rowspan="2">°C</td></tr><tr><td>Storage,  $T_{stg}$ </td><td>-55</td><td>150</td></tr></table>

(1) Stresses beyond those listed under Absolute Maximum Ratings may cause permanent damage to the device. These are stress ratings only, which do not imply functional operation of the device at these or any other conditions beyond those indicated under Recommended Operating Conditions. Exposure to absolute-maximum-rated conditions for extended periods may affect device reliability.
(2) The absolute maximum rating is V<sub>IN</sub> + 0.3 V or 7.0 V, whichever is smaller.

6.2 ESD Ratings

<table><tr><td colspan="3"></td><td>VALUE</td><td>UNIT</td></tr><tr><td rowspan="2"> $V_{(ESD)}$ </td><td rowspan="2">Electrostatic discharge</td><td>Human-body model (HBM), per ANSI/ESDA/JEDEC JS-001(1)</td><td>±2000</td><td rowspan="2">V</td></tr><tr><td>Charged-device model (CDM), per JEDEC specification JESD22-C101(2)</td><td>±500</td></tr></table>

(1) JEDEC document JEP155 states that 500-V HBM allows safe manufacturing with a standard ESD control process.
(2) JEDEC document JEP157 states that 250-V CDM allows safe manufacturing with a standard ESD control process.

## 6.3 Recommended Operating Conditions

over junction temperature range (unless otherwise noted)

<table><tr><td colspan="2"></td><td>MIN</td><td>NOM</td><td>MAX</td><td>UNIT</td></tr><tr><td> $V_{IN}$ </td><td>Input supply voltage range</td><td>1.1</td><td></td><td>6.5</td><td>V</td></tr><tr><td> $V_{BIAS}$ </td><td>Bias supply voltage range(1)</td><td>3.0</td><td></td><td>6.5</td><td>V</td></tr><tr><td> $V_{OUT}$ </td><td>Output voltage range (TPS7A8400A)(2)</td><td>0.8</td><td></td><td>5.15</td><td>V</td></tr><tr><td> $V_{OUT}$ </td><td>Output voltage range (TPS7A8401A)(2)</td><td>0.5</td><td></td><td>5.15</td><td>V</td></tr><tr><td> $V_{EN}$ </td><td>Enable voltage range</td><td>0</td><td></td><td> $V_{IN}$ </td><td>V</td></tr><tr><td> $I_{OUT}$ </td><td>Output current</td><td>0</td><td></td><td>3</td><td>A</td></tr><tr><td> $C_{IN}$ </td><td>Input capacitor</td><td>10</td><td>47</td><td></td><td>μF</td></tr><tr><td> $C_{OUT}$ </td><td>Output capacitor</td><td>47</td><td>47 || 10 ||  $10^{(3)}$ </td><td></td><td>μF</td></tr><tr><td> $C_{BIAS}$ </td><td>Bias pin capacitor</td><td>1</td><td>10</td><td></td><td>μF</td></tr><tr><td> $R_{PG}$ </td><td>Power-good pullup resistance</td><td>10</td><td></td><td>100</td><td>kΩ</td></tr><tr><td> $C_{NR/SS}$ </td><td>NR/SS capacitor</td><td></td><td>10</td><td></td><td>nF</td></tr><tr><td> $C_{FF}$ </td><td>Feed-forward capacitor</td><td></td><td>10</td><td></td><td>nF</td></tr><tr><td> $R_1$ </td><td>Top resistor value in feedback network for adjustable operation</td><td></td><td> $12.1^{(4)}$ </td><td></td><td>kΩ</td></tr><tr><td> $R_2$ </td><td>Bottom resistor value in feedback network for adjustable operation</td><td></td><td></td><td> $160^{(5)}$ </td><td>kΩ</td></tr><tr><td> $T_J$ </td><td>Operating junction temperature</td><td>-40</td><td></td><td>125</td><td>°C</td></tr></table>

(1) BIAS supply is required when the $\nabla _ { \mathbb { M } }$ supply is below 1.4 V. Conversely, no BIAS supply is required when the $\nabla _ { \mathbb { M } }$ supply is higher than or equal to 1.4 V. A BIAS supply helps improve dc and ac performance for $V _ { | \mathsf { N } }   \leq   2 . 2   \mathsf { V } .$

(2) This output voltage range does not include device accuracy or accuracy of the feedback resistors.

(3) The recommended output capacitors are selected to optimize PSRR for the frequency range of 400 kHz to 700 kHz. This frequency range is a typical value for dc-dc supplies.

(4) The 12.1-kΩ resistor is selected to optimize PSRR and noise by matching the internal $\mathsf { R } _ { 1 }$ value.

(5) The upper limit for the $\mathsf { R } _ { 2 }$ resistor is to ensure accuracy by making the current through the feedback network much larger than the leakage current into the feedback node.

## 6.4 Thermal Information

<table><tr><td rowspan="3" colspan="2">THERMAL METRIC(1)</td><td>TPS7A84A</td><td rowspan="3">UNIT</td></tr><tr><td>RGR (VQFN)</td></tr><tr><td>20 PINS</td></tr><tr><td> $R_{\theta JA}$ </td><td>Junction-to-ambient thermal resistance</td><td>43.4</td><td>°C/W</td></tr><tr><td> $R_{\theta JC(top)}$ </td><td>Junction-to-case (top) thermal resistance</td><td>36.8</td><td>°C/W</td></tr><tr><td> $R_{\theta JB}$ </td><td>Junction-to-board thermal resistance</td><td>17.6</td><td>°C/W</td></tr><tr><td> $\psi_{JT}$ </td><td>Junction-to-top characterization parameter</td><td>0.8</td><td>°C/W</td></tr><tr><td> $\psi_{JB}$ </td><td>Junction-to-board characterization parameter</td><td>17.6</td><td>°C/W</td></tr><tr><td> $R_{\theta JC(bot)}$ </td><td>Junction-to-case (bottom) thermal resistance</td><td>3.4</td><td>°C/W</td></tr></table>

(1) For more information about traditional and new thermal metrics, see the [Semiconductor and IC Package Thermal Metrics](http://www.ti.com/lit/an/spra953c/spra953c.pdf) application report.

## 6.5 Electrical Characteristics: General

Over operating junction temperature range $( \mathsf{T}_{\mathsf{J}} = - 40^{\circ} \mathsf{C}$ to +125°C), $V _ { \mathrm { { I N } } } = 1 . 4 V$ or $V_{IN} = V_{OUT(norm)} + 0.4V$ (whichever is greater), $V _ { \mathrm { B I A S } } = \mathrm { o p e n }$ $V_{\mathrm{OUT(norm)}} = 0.8V^{(1)}$ , OUT connected to 50 Ω to GND(2), $V_{\mathrm{EN}}=1.1 \mathrm{V}, \dot{C}_{\mathrm{IN}}=10$ μF, $\mathsf { C } _ { \mathsf { O U T } } = 4 7 ~ \mu \mathsf { F } ,$ $C_{NR/SS}=0\mathrm{~NF}$ without $\mathsf { C } _ { \mathsf { F F } }$ , and PG pin pulled up to $\nabla _ { \mathbb { M } }$ with 100 kΩ, unless otherwise noted. Typical values are at $T _ { \mathsf { J } } = 2 5 ^ { \circ } \mathsf { C } .$

<table><tr><td colspan="2">PARAMETER</td><td>TEST CONDITIONS</td><td>MIN</td><td>TYP</td><td>MAX</td><td>UNIT</td></tr><tr><td> $V_{UVLO1(IN)}$ </td><td>Input supply UVLO with BIAS</td><td> $V_{IN}$  rising with  $V_{BIAS}=3.0 V$ </td><td></td><td>1.02</td><td>1.085</td><td>V</td></tr><tr><td> $V_{HYS1(IN)}$ </td><td> $V_{UVLO1(IN)}$  hysteresis</td><td> $V_{BIAS}=3.0 V$ </td><td></td><td>320</td><td></td><td>mV</td></tr><tr><td> $V_{UVLO2(IN)}$ </td><td>Input supply UVLO without BIAS</td><td> $V_{IN}$  rising</td><td></td><td>1.31</td><td>1.39</td><td>V</td></tr><tr><td> $V_{HYS2(IN)}$ </td><td> $V_{UVLO2(IN)}$  hysteresis</td><td></td><td></td><td>253</td><td></td><td>mV</td></tr><tr><td> $V_{UVLO(BIAS)}$ </td><td>Bias supply UVLO</td><td> $V_{BIAS}$  rising,  $V_{IN}=1.1 V$ </td><td></td><td>2.83</td><td>2.9</td><td>V</td></tr><tr><td> $V_{HYS(BIAS)}$ </td><td> $V_{UVLO(BIAS)}$  hysteresis</td><td> $V_{IN}=1.1 V$ </td><td></td><td>290</td><td></td><td>mV</td></tr><tr><td> $I_{EN}$ </td><td>EN pin current</td><td> $V_{IN}=6.5 V, V_{EN}=0 V and 6.5 V$ </td><td>-0.1</td><td></td><td>0.1</td><td>μA</td></tr><tr><td> $I_{BIAS}$ </td><td>BIAS pin current</td><td> $V_{IN}=1.1 V, V_{BIAS}=6.5 V, V_{OUT(nom)}=0.8 V, I_{OUT}=3 A$ </td><td></td><td>2.4</td><td>3.5</td><td>mA</td></tr><tr><td> $V_{IL(EN)}$ </td><td>EN pin low-level input voltage (disable device)</td><td></td><td>0</td><td></td><td>0.5</td><td>V</td></tr><tr><td> $V_{IH(EN)}$ </td><td>EN pin high-level input voltage (enable device)</td><td></td><td>1.1</td><td></td><td>6.5</td><td>V</td></tr><tr><td> $V_{OL(PG)}$ </td><td>PG pin low-level output voltage</td><td> $V_{OUT}<V_{IT(PG)}, I_{PG}=-1 mA (current into device)$ </td><td></td><td></td><td>0.4</td><td>V</td></tr><tr><td> $I_{kg(PG)}$ </td><td>PG pin leakage current</td><td> $V_{OUT}>V_{IT(PG)}, V_{PG}=6.5 V$ </td><td></td><td></td><td>1</td><td>μA</td></tr><tr><td> $I_{NR/SS}$ </td><td>NR/SS pin charging current</td><td> $V_{NR/SS}=GND, V_{IN}=6.5 V$ </td><td>4.0</td><td>6.6</td><td>9.0</td><td>μA</td></tr><tr><td> $I_{FB}$ </td><td>FB pin leakage current</td><td> $V_{IN}=6.5 V$ </td><td>-100</td><td></td><td>100</td><td>nA</td></tr><tr><td rowspan="2"> $T_{sd}$ </td><td rowspan="2">Thermal shutdown temperature</td><td>Shutdown, temperature increasing</td><td></td><td>160</td><td></td><td rowspan="2">°C</td></tr><tr><td>Reset, temperature decreasing</td><td></td><td>140</td><td></td></tr><tr><td> $T_J$ </td><td>Operating junction temperature</td><td></td><td>-40</td><td></td><td>125</td><td>°C</td></tr></table>

(1) $\mathsf { V _ { O U T ( n o m ) } }$ is the calculated $\mathsf { V _ { O U T } }$ target value from the ANY-OUT in a fixed configuration. In an adjustable configuration, $\mathsf { V _ { O U T ( n o m ) } }$ is the expected $\mathsf { V _ { O U T } }$ value set by the external feedback resistors.

(2) This $5 0 - \Omega$ load is disconnected when the test conditions specify $\mathsf { a n l } _ { \mathsf { O U T } }$ value.

## 6.6 Electrical Characteristics: TPS7A8400A

Over operating junction temperature range (T<sub>J</sub> = –40°C to +125°C), $V _ { \mathrm { { I N } } } = 1 . 4 V$ or $V _ { \mathsf { I N } } = V _ { \mathsf { O U T ( n o m ) } } + 0 . 4 \; \mathsf { V }$ (whichever is greater), $\mathrm{V}_{\mathrm{B} \mathrm{I} \mathrm{AS}}=\mathrm{open}, \mathrm{V}_{\mathrm{OUT}(\mathrm{norm})}=0.8 \mathrm{V}^{(1)}$ , OUT connected to 50 Ω to GND(2), $V_{\mathrm{EN}}=1.1 \mathrm{V}, \dot{C}_{\mathrm{IN}}=10$ μF, $\mathsf { C } _ { \mathsf { O U T } } = 4 7 ~ \mu \mathsf { F } ,$, without , and PG pin pulled up to with 100 kΩ, unless otherwise noted. Typical values are at

<table><tr><td colspan="3">PARAMETER</td><td colspan="2">TEST CONDITIONS</td><td>MIN</td><td>TYP</td><td>MAX</td><td>UNIT</td></tr><tr><td> $V_{FB}$ </td><td colspan="2">Feedback voltage</td><td colspan="2"></td><td colspan="3">0.8</td><td>V</td></tr><tr><td> $V_{NR/SS}$ </td><td colspan="2">NR/SS pin voltage</td><td colspan="2"></td><td colspan="3">0.8</td><td>V</td></tr><tr><td rowspan="4"> $V_{OUT}$ </td><td rowspan="4">Output voltage</td><td>Range</td><td colspan="2">Using the ANY-OUT pins</td><td colspan="2">0.8 - 1.0%</td><td>3.95 + 1.0%</td><td rowspan="2">V</td></tr><tr><td>Range</td><td colspan="2">Using external resistors(3)</td><td colspan="2">0.8 - 1.0%</td><td>5.15 + 1.0%</td></tr><tr><td>Accuracy(3)(4)</td><td colspan="2">0.8 V ≤  $V_{OUT}$  ≤ 5.15(5)V, 5 mA ≤  $I_{OUT}$  ≤ 3 A, over  $V_{IN}$ </td><td colspan="2">-1.0%</td><td>1.0%</td><td rowspan="2"></td></tr><tr><td>Accuracy with BIAS</td><td colspan="2">1.1V ≤  $V_{IN}$  ≤ 2.2 V, 5 mA ≤  $I_{OUT}$  ≤ 3 A, 3.0 V ≤  $V_{BIAS}$  ≤ 6.5 V</td><td colspan="2">-0.75%</td><td>0.75%</td></tr><tr><td> $\Delta V_{OUT}/ \Delta V_{IN}$ </td><td colspan="2">Line regulation</td><td colspan="2"> $I_{OUT}$ = 5 mA, 1.4 V ≤  $V_{IN}$  ≤ 6.5 V</td><td colspan="3">0.03</td><td>mV/V</td></tr><tr><td rowspan="3"> $\Delta V_{OUT}/ \Delta I_{OUT}$ </td><td rowspan="3" colspan="2">Load regulation</td><td colspan="2">5 mA ≤  $I_{OUT}$  ≤ 3 A, 3.0 V ≤  $V_{BIAS}$  ≤ 6.5 V,  $V_{IN}$ = 1.1 V</td><td colspan="3">0.07</td><td rowspan="3">mV/A</td></tr><tr><td colspan="2">5 mA ≤  $I_{OUT}$  ≤ 3 A</td><td colspan="3">0.08</td></tr><tr><td colspan="2">5 mA ≤  $I_{OUT}$  ≤ 3 A,  $V_{OUT}$ = 5.15 V</td><td colspan="3">0.04</td></tr><tr><td rowspan="4"> $V_{DO}$ </td><td rowspan="4" colspan="2">Dropout voltage</td><td colspan="2"> $V_{IN}$ = 1.4 V,  $I_{OUT}$ = 3 A,  $V_{FB}$ = 0.8 V - 3%</td><td colspan="2">155</td><td>250</td><td rowspan="4">mV</td></tr><tr><td colspan="2"> $V_{IN}$ = 5.4 V,  $I_{OUT}$ = 3 A,  $V_{FB}$ = 0.8 V - 3%</td><td colspan="2">225</td><td>340</td></tr><tr><td colspan="2"> $V_{IN}$ = 5.6 V,  $I_{OUT}$ = 3 A,  $V_{FB}$ = 0.8 V - 3%</td><td colspan="2">270</td><td>450</td></tr><tr><td colspan="2"> $V_{IN}$ = 1.1 V,  $V_{BIAS}$ = 5 V,  $I_{OUT}$ = 3 A,  $V_{FB}$ = 0.8 V - 3%</td><td colspan="2">110</td><td>180</td></tr><tr><td> $I_{LIM}$ </td><td colspan="2">Output current limit</td><td colspan="2"> $V_{OUT}$  forced at 0.9 ×  $V_{OUT(nom)}$ ,  $V_{IN}$ =  $V_{OUT(nom)}$  + 0.4 V</td><td>3.7</td><td>4.2</td><td>4.7</td><td>A</td></tr><tr><td> $I_{SC}$ </td><td colspan="2">Short-circuit current limit</td><td colspan="2"> $R_{LOAD}$ = 20 mΩ, under foldback operation</td><td colspan="3">1.0</td><td>A</td></tr><tr><td rowspan="4">PSRR</td><td rowspan="4" colspan="2">Power-supply ripple rejection</td><td rowspan="4"> $V_{IN}-V_{OUT}$ = 0.4 V, $I_{OUT}$ = 3 A,  $C_{NR/SS}$ = 100 nF, $C_{FF}$ = 10 nF, $C_{OUT}$ = 22 μF</td><td>f = 10 kHz, $V_{OUT}$ = 0.8 V, $V_{BIAS}$ = 5.0 V</td><td colspan="3">42</td><td rowspan="4">dB</td></tr><tr><td>f = 500 kHz,  $V_{OUT}$ = 0.8 V,  $V_{BIAS}$ = 5.0 V</td><td colspan="3">39</td></tr><tr><td>f = 10 kHz, $V_{OUT}$ = 5.0 V</td><td colspan="3">40</td></tr><tr><td>f = 500 kHz,  $V_{OUT}$ = 5.0 V</td><td colspan="3">25</td></tr><tr><td rowspan="2"> $V_n$ </td><td rowspan="2" colspan="2">Output noise voltage</td><td colspan="2">BW = 10 Hz to 100 kHz,  $V_{IN}$ = 1.1 V, $V_{OUT}$ = 0.8 V,  $V_{BIAS}$ = 5.0 V,  $I_{OUT}$ = 3 A, $C_{NR/SS}$ = 100 nF,  $C_{FF}$ = 10 nF, $C_{OUT}$ = 47 μF || 10μF || 10μF</td><td colspan="3">4.4</td><td rowspan="2">μ $V_{RMS}$ </td></tr><tr><td colspan="2">BW = 10 Hz to 100 kHz, $V_{OUT}$ = 5.0 V,  $I_{OUT}$ = 3 A,  $C_{NR/SS}$ = 100 nF, $C_{FF}$ = 10 nF,  $C_{OUT}$ = 47 μF || 10μF || 10μF</td><td colspan="3">7.7</td></tr><tr><td rowspan="3"> $I_{GND}$ </td><td rowspan="3" colspan="2">GND pin current</td><td colspan="2"> $V_{IN}$ = 6.5 V,  $I_{OUT}$ = 5mA</td><td colspan="2">3</td><td>4</td><td rowspan="2">mA</td></tr><tr><td colspan="2"> $V_{IN}$ = 1.4 V,  $I_{OUT}$ = 3A</td><td colspan="2">4.3</td><td>5.5</td></tr><tr><td colspan="2">Shutdown, PG = open,  $V_{IN}$ = 6.5 V,  $V_{EN}$ = 0.5 V</td><td colspan="2">1.2</td><td>25</td><td>μA</td></tr><tr><td> $V_{IT(PG)}$ </td><td colspan="2">PG pin threshold</td><td colspan="2">For falling  $V_{OUT}$ </td><td>82% x  $V_{OUT}$ </td><td>88% x  $V_{OUT}$ </td><td>93% x  $V_{OUT}$ </td><td>V</td></tr><tr><td> $V_{HYS(PG)}$ </td><td colspan="2">PG pin hysteresis</td><td colspan="2">For rising  $V_{OUT}$ </td><td colspan="3">2% x  $V_{OUT}$ </td><td>V</td></tr></table>

(1) $\mathsf { V _ { O U T ( n o m ) } }$ is the calculated $\mathsf { V } _ { \mathsf { O U T } }$ target value from the ANY-OUT in a fixed configuration. In an adjustable configuration, $\mathsf { V _ { O U T ( n o m ) } }$ is the expected $\nabla _ { \mathsf { O U T } }$ value set by the external feedback resistors.
(2) This 50-Ω load is disconnected when the test conditions specify an $\mathsf { I _ { O U T } }$ value.
(3) When the device is connected to external feedback resistors at the FB pin, external resistor tolerances are not included.
(4) The device is not tested under conditions where $V _ { \mathrm { I N } } > V _ { \mathrm { O U T } } + 1 . 7 V$ and $\mathsf { I } _ { \mathsf { O U T } } = 3 \mathsf { A } ,$ because the power dissipation is higher than the maximum rating of the package.
(5) For

## 6.7 Electrical Characteristics: TPS7A8401A

Over operating junction temperature range $( \mathsf{T}_{\mathsf{J}} = - 40^{\circ} \mathsf{C}$ to +125°C), $V _ { \mathrm { { I N } } } = 1 . 4 V$ or $V _ { \mathsf { I N } } = V _ { \mathsf { O U T ( n o m ) } } + 0 . 4 V$ (whichever is greater), $\mathrm{V}_{\mathrm{B} \mathrm{I} \mathrm{AS}}=\mathrm{open}, \mathrm{V}_{\mathrm{OUT}(\mathrm{norm})}=0.5 \mathrm{V}^{(1)}$ , OUT connected to 50 Ω to GND(2), $V_{\mathrm{EN}}=1.1 \mathrm{V}, \dot{C}_{\mathrm{IN}}=10$ μF, $\mathsf { C } _ { \mathsf { O U T } } = 4 7 ~ \mu \mathsf { F } ,$ $C_{NR/SS}=0\mathrm{~下}$ , without $\mathsf { C } _ { \mathsf { F F } }$ , and PG pin pulled up to $\nabla _ { \mathbb { M } }$ with 100 kΩ, unless otherwise noted. Typical values are at $T _ { \mathsf { J } } = 2 5 ^ { \circ } \mathsf { C } .$

<table><tr><td colspan="3">PARAMETER</td><td colspan="2">TEST CONDITIONS</td><td>MIN</td><td>TYP</td><td>MAX</td><td>UNIT</td></tr><tr><td> $V_{FB}$ </td><td colspan="2">Feedback voltage</td><td colspan="2"></td><td colspan="3">0.5</td><td>V</td></tr><tr><td> $V_{NR/SS}$ </td><td colspan="2">NR/SS pin voltage</td><td colspan="2"></td><td colspan="3">0.5</td><td>V</td></tr><tr><td rowspan="4"> $V_{OUT}$ </td><td rowspan="4">Output voltage</td><td>Range</td><td colspan="2">Using the ANY-OUT pins</td><td colspan="2">0.5 - 1.2%</td><td>2.075 + 1.0%</td><td rowspan="2">V</td></tr><tr><td>Range</td><td colspan="2">Using external resistors(3)</td><td colspan="2">0.5 - 1.2%</td><td>5.15 + 1.0%</td></tr><tr><td>Accuracy(3)(4)</td><td colspan="2">0.5 V ≤  $V_{OUT}$  ≤ 5.15(5)V, 5 mA ≤  $I_{OUT}$  ≤ 3 A, over  $V_{IN}$ </td><td colspan="2">-1.25%</td><td>1.25%</td><td></td></tr><tr><td>Accuracy with BIAS</td><td colspan="2"> $V_{IN}$ = 1.1 V,  $V_{OUT}$ = 0.5V, 5 mA ≤  $I_{OUT}$  ≤ 3 A, 3.0 V ≤  $V_{BIAS}$  ≤ 6.5 V</td><td colspan="2">-1.0%</td><td>1.1%</td><td></td></tr><tr><td> $\Delta V_{OUT}/ \Delta V_{IN}$ </td><td colspan="2">Line regulation</td><td colspan="2"> $I_{OUT}$ = 5 mA, 1.4 V ≤  $V_{IN}$  ≤ 6.5 V</td><td colspan="3">0.03</td><td>mV/V</td></tr><tr><td rowspan="3"> $\Delta V_{OUT}/ \Delta I_{OUT}$ </td><td rowspan="3" colspan="2">Load regulation</td><td colspan="2">5 mA ≤  $I_{OUT}$  ≤ 3 A, 3.0 V ≤  $V_{BIAS}$  ≤ 6.5 V,  $V_{IN}$ = 1.1 V</td><td colspan="3">0.07</td><td rowspan="3">mV/A</td></tr><tr><td colspan="2">5 mA ≤  $I_{OUT}$  ≤ 3 A</td><td colspan="3">0.08</td></tr><tr><td colspan="2">5 mA ≤  $I_{OUT}$  ≤ 3 A,  $V_{OUT}$ = 5.15 V</td><td colspan="3">0.04</td></tr><tr><td rowspan="4"> $V_{DO}$ </td><td rowspan="4" colspan="2">Dropout voltage</td><td colspan="2"> $V_{IN}$ = 1.4 V,  $I_{OUT}$ = 3 A,  $V_{FB}$ = 0.5 V - 3%</td><td colspan="2">155</td><td>260</td><td rowspan="4">mV</td></tr><tr><td colspan="2"> $V_{IN}$ = 5.4 V,  $I_{OUT}$ = 3 A,  $V_{FB}$ = 0.5 V - 3%</td><td colspan="2">225</td><td>375</td></tr><tr><td colspan="2"> $V_{IN}$ = 5.6 V,  $I_{OUT}$ = 3 A,  $V_{FB}$ = 0.5 V - 3%</td><td colspan="2">270</td><td>490</td></tr><tr><td colspan="2"> $V_{IN}$ = 1.1 V,  $V_{BIAS}$ = 5 V,  $I_{OUT}$ = 3 A,  $V_{FB}$ = 0.5 V - 3%</td><td colspan="2">110</td><td>180</td></tr><tr><td> $I_{LIM}$ </td><td colspan="2">Output current limit</td><td colspan="2"> $V_{OUT}$  forced at 0.9 ×  $V_{OUT(nom)}$ ,  $V_{IN}$ =  $V_{OUT(nom)}$  + 0.4 V</td><td>3.3</td><td>4.2</td><td>4.75</td><td>A</td></tr><tr><td> $I_{SC}$ </td><td colspan="2">Short-circuit current limit</td><td colspan="2"> $R_{LOAD}$ = 20 mΩ, under foldback operation</td><td colspan="3">2.5</td><td>A</td></tr><tr><td rowspan="4">PSRR</td><td rowspan="4" colspan="2">Power-supply ripple rejection</td><td rowspan="4"> $V_{IN}-V_{OUT}$ = 0.4 V, $I_{OUT}$ = 3 A,  $C_{NR/SS}$ = 100 nF, $C_{FF}$ = 10 nF, $C_{OUT}$ = 22 μF</td><td>f = 10 kHz, $V_{OUT}$ = 0.5 V, $V_{BIAS}$ = 5.0 V</td><td colspan="3">42</td><td rowspan="4">dB</td></tr><tr><td>f = 500 kHz,  $V_{OUT}$ = 0.5 V,  $V_{BIAS}$ = 5.0 V</td><td colspan="3">39</td></tr><tr><td>f = 10 kHz, $V_{OUT}$ = 5.0 V</td><td colspan="3">40</td></tr><tr><td>f = 500 kHz,  $V_{OUT}$ = 5.0 V</td><td colspan="3">25</td></tr><tr><td rowspan="2"> $V_{n}$ </td><td rowspan="2" colspan="2">Output noise voltage</td><td colspan="2">BW = 10 Hz to 100 kHz,  $V_{IN}$ = 1.1 V, $V_{OUT}$ = 0.5 V,  $V_{BIAS}$ = 5.0 V,  $I_{OUT}$ = 3 A, $C_{NR/SS}$ = 100 nF,  $C_{FF}$ = 10 nF, $C_{OUT}$ = 47 μF || 10μF || 10μF</td><td colspan="3">4.8</td><td rowspan="2">μ $V_{RMS}$ </td></tr><tr><td colspan="2">BW = 10 Hz to 100 kHz, $V_{OUT}$ = 5.0 V,  $I_{OUT}$ = 3 A,  $C_{NR/SS}$ = 100 nF, $C_{FF}$ = 10 nF, $C_{OUT}$ = 47 μF || 10μF || 10μF</td><td colspan="3">15.8</td></tr><tr><td rowspan="3"> $I_{GND}$ </td><td rowspan="3" colspan="2">GND pin current</td><td colspan="2"> $V_{IN}$ = 6.5 V,  $I_{OUT}$ = 5 mA</td><td colspan="2">3</td><td>4.3</td><td rowspan="2">mA</td></tr><tr><td colspan="2"> $V_{IN}$ = 1.4 V,  $I_{OUT}$ = 3 A</td><td colspan="2">4.3</td><td>5.5</td></tr><tr><td colspan="2">Shutdown, PG = open,  $V_{IN}$ = 6.5 V,  $V_{EN}$ = 0.5 V</td><td colspan="2">1.2</td><td>25</td><td>μA</td></tr><tr><td> $V_{IT(PG)}$ </td><td colspan="2">PG pin threshold</td><td colspan="2">For falling  $V_{OUT}$ </td><td>80% x  $V_{OUT}$ </td><td>86% x  $V_{OUT}$ </td><td>91% x  $V_{OUT}$ </td><td>V</td></tr><tr><td> $V_{HYS(PG)}$ </td><td colspan="2">PG pin hysteresis</td><td colspan="2">For rising  $V_{OUT}$ </td><td colspan="3">5% x  $V_{OUT}$ </td><td>V</td></tr></table>

(1) $\mathsf { V _ { O U T ( n o m ) } }$ is the calculated $\mathsf { V } _ { \mathsf { O U T } }$ target value from the ANY-OUT in a fixed configuration. In an adjustable configuration, $\mathsf { V _ { O U T ( n o m ) } }$ is the expected $\mathsf { V _ { O U T } }$ value set by the external feedback resistors.

(2) This 50-Ω load is disconnected when the test conditions specify an $\mathsf { I _ { O U T } }$ value.

(3) When the device is connected to external feedback resistors at the FB pin, external resistor tolerances are not included.

(4) The device is not tested under conditions where $V _ { \mathrm { I N } } > V _ { \mathrm { O U T } } + 1 . 7 V$ and $\mathsf { I } _ { \mathsf { O U T } } = 3 \mathsf { A } ,$ because the power dissipation is higher than the maximum rating of the package.

(5) For $V_{\mathrm{OUT}} \leq 5V, V_{\mathrm{IN}} = V_{\mathrm{OUT}} + 0.4V;$ For $V_{\mathrm{OUT}}>5V,V_{\mathrm{IN}}=V_{\mathrm{OUT}}+0.45V$

## 6.8 Typical Characteristics: TPS7A8400A

at $\mathrm{T}_{\mathrm{A}}=25^{\circ} \mathrm{C}, \mathrm{V}_{\mathrm{IN}}=1.4 \mathrm{V}$ or $V_{IN} = V_{OUT(norm)} + 0.4V$ (w hichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 8   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I } } 0 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O } } { \mathsf { U } } { \mathsf { T } } } = 4 7 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N } } { \mathsf { R } } / { \mathsf { S } } { \mathsf { S } } } = 0$ nF, no C<sub>FF</sub>, and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_8_chart_body_8.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | IOUT = 0.1 A (dB) | IOUT = 0.5 A (dB) | IOUT = 1.0 A (dB) | IOUT = 2.0 A (dB) | IOUT = 2.5 A (dB) | IOUT = 3.0 A (dB) |
| --- | --- | --- | --- | --- | --- | --- |
| 1x10^1 | ~60 | ~60 | ~60 | ~60 | ~60 | ~60 |
| 1x10^2 | ~65 | ~66 | ~66 | ~64 | ~64 | ~63 |
| 1x10^3 | ~65 | ~64 | ~62 | ~58 | ~55 | ~50 |
| 1x10^4 | ~58 | ~55 | ~50 | ~43 | ~38 | ~33 |
| 1x10^5 | ~40 | ~38 | ~33 | ~28 | ~23 | ~20 |
| 1x10^6 | ~25 | ~24 | ~23 | ~22 | ~21 | ~20 |
| 1x10^7 | ~23 | ~21 | ~20 | ~19 | ~18 | ~17 |
</details>

Figure 6-1. PSRR vs Frequency and I<sub>OUT</sub>

![](images/page_8_chart_body_10.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VIN = 1.10 V (dB) | VIN = 1.15 V (dB) | VIN = 1.20 V (dB) | VIN = 1.25 V (dB) | VIN = 1.30 V (dB) | VIN = 1.35 V (dB) | VIN = 1.40 V (dB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1x10^1 | ~60 | ~60 | ~60 | ~60 | ~60 | ~60 | ~60 |
| 1x10^2 | ~63 | ~65 | ~65 | ~65 | ~65 | ~65 | ~65 |
| 1x10^3 | ~52 | ~58 | ~60 | ~62 | ~63 | ~64 | ~64 |
| 1x10^4 | ~38 | ~42 | ~45 | ~48 | ~50 | ~52 | ~53 |
| 1x10^5 | ~22 | ~28 | ~32 | ~35 | ~38 | ~40 | ~42 |
| 1x10^6 | ~22 | ~28 | ~32 | ~35 | ~38 | ~40 | ~42 |
| 1x10^7 | ~16 | ~16 | ~16 | ~16 | ~16 | ~16 | ~16 |
</details>

Figure 6-2. PSRR vs Frequency and $\mathbf { v } _ { \mathbb { M } }$ With Bias

![](images/page_8_chart_body_12.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VBIAS = 0 V (dB) | VBIAS = 3.0 V (dB) | VBIAS = 5.0 V (dB) | VBIAS = 6.5 V (dB) |
| --- | --- | --- | --- | --- |
| 1x10^1 | ~52 | ~59 | ~60 | ~60 |
| 1x10^2 | ~52 | ~64 | ~65 | ~65 |
| 1x10^3 | ~51 | ~66 | ~65 | ~65 |
| 1x10^4 | ~40 | ~64 | ~64 | ~64 |
| 1x10^5 | ~25 | ~38 | ~38 | ~38 |
| 1x10^6 | ~35 | ~35 | ~35 | ~35 |
| 1x10^7 | ~20 | ~20 | ~20 | ~20 |
</details>

Figure 6-3. PSRR vs Frequency and $\mathbf { v _ { B l A s } }$

![](images/page_8_chart_body_14.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VIN = 1.1 V, VBIAS = 5 V (dB) | VIN = 1.2 V, VBIAS = 5 V (dB) | VIN = 1.4 V, VBIAS = 0 V (dB) | VIN = 2.5 V, VBIAS = 0 V (dB) | VIN = 5.0 V, VBIAS = 0 V (dB) |
| --- | --- | --- | --- | --- | --- |
| 1x10^1 | ~61 | ~60 | ~52 | ~58 | ~56 |
| 1x10^2 | ~65 | ~66 | ~52 | ~64 | ~63 |
| 1x10^3 | ~63 | ~64 | ~51 | ~64 | ~64 |
| 1x10^4 | ~50 | ~58 | ~42 | ~62 | ~68 |
| 1x10^5 | ~35 | ~38 | ~28 | ~45 | ~50 |
| 1x10^6 | ~32 | ~33 | ~25 | ~40 | ~48 |
| 1x10^7 | ~20 | ~20 | ~20 | ~20 | ~20 |
</details>

Figure 6-4. PSRR vs Frequency and $\mathbf { v } _ { \mathbb { M } }$

![](images/page_8_chart_body_16.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VOUT = 0.8 V (dB) | VOUT = 0.9 V (dB) | VOUT = 1.1 V (dB) | VOUT = 1.2 V (dB) | VOUT = 1.5 V (dB) | VOUT = 1.8 V (dB) | VOUT = 2.5 V (dB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1x10^1 | ~60 | ~60 | ~60 | ~60 | ~60 | ~60 | ~60 |
| 1x10^2 | ~62 | ~63 | ~64 | ~65 | ~64 | ~63 | ~62 |
| 1x10^3 | ~45 | ~45 | ~45 | ~45 | ~45 | ~45 | ~45 |
| 1x10^4 | ~35 | ~35 | ~35 | ~35 | ~35 | ~35 | ~35 |
| 1x10^5 | ~20 | ~20 | ~20 | ~20 | ~20 | ~20 | ~20 |
| 1x10^6 | ~38 | ~38 | ~38 | ~38 | ~38 | ~38 | ~38 |
| 1x10^7 | ~16 | ~16 | ~16 | ~16 | ~16 | ~16 | ~16 |
</details>

Figure 6-5. PSRR vs Frequency and $\mathbf { v _ { o u r } }$ With Bias

![](images/page_8_chart_body_18.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VIN = 3.60 V (dB) | VIN = 3.65 V (dB) | VIN = 3.70 V (dB) | VIN = 3.75 V (dB) | VIN = 3.80 V (dB) | VIN = 3.85 V (dB) | VIN = 3.90 V (dB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1x10^1 | ~58 | ~58 | ~58 | ~58 | ~58 | ~58 | ~58 |
| 1x10^2 | ~54 | ~56 | ~58 | ~59 | ~60 | ~60 | ~60 |
| 1x10^3 | ~38 | ~42 | ~46 | ~49 | ~51 | ~52 | ~53 |
| 1x10^4 | ~32 | ~38 | ~42 | ~45 | ~48 | ~49 | ~50 |
| 1x10^5 | ~20 | ~24 | ~28 | ~31 | ~34 | ~36 | ~37 |
| 1x10^6 | ~20 | ~22 | ~26 | ~29 | ~32 | ~34 | ~35 |
| 1x10^7 | ~15 | ~15 | ~15 | ~15 | ~15 | ~15 | ~15 |
</details>

Figure 6-6. PSRR vs Frequency and $\mathbf { v } _ { \mathbb { M } }$ (V<sub>OUT</sub> = 3.3 V)

## 6.8 Typical Characteristics: TPS7A8400A (continued)

at $\mathrm{T}_{\mathrm{A}}=25^{\circ} \mathrm{C}, \mathrm{V}_{\mathrm{IN}}=1.4 \mathrm{V}$ or $V_{IN} = V_{OUT(norm)} + 0.4V$ (w hichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 8   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = $\mathsf { = 1 0 \mu F , C _ { O U T } = 4 7 \mu F , C _ { N R / S S } = 0 }$ nF, no C<sub>FF</sub>, and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_9_chart_body_8.jpg)

<details>
<summary>line</summary>

| 1x10^1 | ~68 | ~68 | ~72 | ~68 | ~68 |
| --- | --- | --- | --- | --- | --- |
| 1x10^2 | ~63 | ~63 | ~63 | ~63 | ~63 |
| 1x10^3 | ~48 | ~48 | ~48 | ~48 | ~48 |
| 1x10^4 | ~35 | ~35 | ~35 | ~35 | ~35 |
| 1x10^5 | ~20 | ~20 | ~22 | ~22 | ~28 |
| 1x10^6 | ~35 | ~35 | ~35 | ~35 | ~35 |
| 1x10^7 | ~15 | ~15 | ~10 | ~18 | ~15 |
</details>

Figure 6-7. PSRR vs Frequency and $\mathbf { c } _ { \mathsf { o u r } }$

![](images/page_9_chart_body_10.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VBIAS = 3.0 V (dB) | VBIAS = 5.0 V (dB) | VBIAS = 6.5 V (dB) |
| --- | --- | --- | --- |
| 1x10^1 | ~75 | ~72 | ~78 |
| 1x10^2 | ~72 | ~72 | ~72 |
| 1x10^3 | ~72 | ~72 | ~72 |
| 1x10^4 | ~78 | ~78 | ~78 |
| 2x10^4 | ~96 | ~92 | ~94 |
| 1x10^5 | ~68 | ~68 | ~68 |
| 1x10^6 | ~78 | ~78 | ~78 |
| 1x10^7 | ~96 | ~96 | ~96 |
</details>

Figure 6-8. $\mathbf { v _ { B l A S } }$ PSRR vs Frequency

![](images/page_9_chart_body_12.jpg)

<details>
<summary>line</summary>

| Output Voltage (V) | IOUT = 1.0 A (µVRMS) | IOUT = 2.0 A (µVRMS) | IOUT = 3.0 A (µVRMS) |
| --- | --- | --- | --- |
| 0.7 | ~4.5 | ~4.5 | ~4.6 |
| 1.2 | ~5.0 | ~5.0 | ~5.1 |
| 1.8 | ~5.8 | ~5.8 | ~5.9 |
| 2.4 | ~6.7 | ~6.7 | ~6.8 |
| 3.0 | ~7.6 | ~7.6 | ~7.7 |
| 3.6 | ~8.6 | ~8.6 | ~8.8 |
| 4.2 | ~9.7 | ~9.7 | ~10.0 |
| 4.8 | ~10.9 | ~10.9 | ~11.2 |
| 5.0 | ~11.3 | ~11.3 | ~11.6 |
</details>

Figure 6-9. Output Voltage Noise vs $\mathbf { v _ { o u r } }$

![](images/page_9_chart_body_14.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VOUT = 5.0 V, 11.7 µVRMS \((\mu V/\sqrt{Hz})\) | VOUT = 3.3 V, 8.3 µVRMS \((\mu V/\sqrt{Hz})\) | VOUT = 1.5 V, 5.4 µVRMS \((\mu V/\sqrt{Hz})\) | VOUT = 0.8 V, 4.5 µVRMS \((\mu V/\sqrt{Hz})\) |
| --- | --- | --- | --- | --- |
| 1x10^1 | ~1.2 | ~1.0 | ~0.4 | ~0.2 |
| 1x10^2 | ~0.6 | ~0.4 | ~0.2 | ~0.08 |
| 1x10^3 | ~0.1 | ~0.08 | ~0.04 | ~0.02 |
| 1x10^4 | ~0.02 | ~0.02 | ~0.02 | ~0.015 |
| 1x10^5 | ~0.02 | ~0.02 | ~0.02 | ~0.02 |
| 1x10^6 | ~0.002 | ~0.002 | ~0.002 | ~0.002 |
| 5x10^6 | ~0.002 | ~0.003 | ~0.002 | ~0.002 |
</details>

Figure 6-10. Output Noise vs Frequency and $\mathbf { v _ { o u r } }$

![](images/page_9_chart_body_16.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | V_IN = 1.4 V, V_BIAS = 5.0 V, 4.5 µVRMS | V_IN = 1.4 V, 6.0 µVRMS | V_IN = 1.5 V, 4.5 µVRMS | V_IN = 1.8 V, 4.5 µVRMS | V_IN = 2.5 V, 4.6 µVRMS | V_IN = 5.0 V, 5.15 µVRMS |
| --- | --- | --- | --- | --- | --- | --- |
| 1x10^1 | ~0.21 | ~0.21 | ~0.21 | ~0.21 | ~0.21 | ~0.27 |
| 1x10^2 | ~0.08 | ~0.08 | ~0.08 | ~0.08 | ~0.08 | ~0.08 |
| 1x10^3 | ~0.02 | ~0.02 | ~0.02 | ~0.02 | ~0.02 | ~0.02 |
| 1x10^4 | ~0.013 | ~0.014 | ~0.013 | ~0.013 | ~0.013 | ~0.013 |
| 1x10^5 | ~0.018 | ~0.025 | ~0.018 | ~0.018 | ~0.018 | ~0.018 |
| 1x10^6 | ~0.002 | ~0.002 | ~0.002 | ~0.002 | ~0.002 | ~0.002 |
| 4x10^6 | ~0.0015 | ~0.0015 | ~0.0015 | ~0.0015 | ~0.0015 | ~0.0015 |
</details>

Figure 6-11. Output Noise vs Frequency and $\mathbf { v } _ { \mathbb { M } }$

![](images/page_9_chart_body_18.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | Noise \((\mu V/\sqrt{Hz})\) :: CNR/SS = 0 nF, 6.2 \(\mu VRMS\) | Noise \((\mu V/\sqrt{Hz})\) :: CNR/SS = 1 nF, 4.9 \(\mu VRMS\) | Noise \((\mu V/\sqrt{Hz})\) :: CNR/SS = 10 nF, 4.4 \(\mu VRMS\) | Noise \((\mu V/\sqrt{Hz})\) :: CNR/SS = 100 nF, 4.35 \(\mu VRMS\) |
| --- | --- | --- | --- | --- |
| 1x10^1 | ~0.21 | ~0.21 | ~0.21 | ~0.21 |
| 1x10^2 | ~0.08 | ~0.08 | ~0.08 | ~0.08 |
| 1x10^3 | ~0.02 | ~0.02 | ~0.02 | ~0.015 |
| 1x10^4 | ~0.02 | ~0.02 | ~0.015 | ~0.015 |
| 1x10^5 | ~0.015 | ~0.015 | ~0.015 | ~0.015 |
| 1x10^6 | ~0.002 | ~0.002 | ~0.002 | ~0.002 |
| 4x10^6 | ~0.002 | ~0.002 | ~0.002 | ~0.002 |
</details>

Figure 6-12. Output Noise vs Frequency and $\mathbf { C _ { N R / S S } }$

## 6.8 Typical Characteristics: TPS7A8400A (continued)

at $\mathsf{T}_{\mathsf{A}} = 25^{\circ} \mathsf{C}, \mathsf{V}_{\mathsf{IN}} = 1.4 \lor \mathsf{or} \mathsf{V}_{\mathsf{IN}} = \mathsf{V}_{\mathsf{OUT(norm)}} + 0.4 \lor$ (w hichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 8   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I } } 0 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O } } { \mathsf { U } } { \mathsf { T } } } = 4 7 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N } } { \mathsf { R } } / { \mathsf { S } } { \mathsf { S } } } = 0$ nF, no C<sub>FF</sub>, and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_10_chart_body_8.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | \(CFF = 0\) nF, 6.2 μVRMS | \(CFF = 0.1\) nF, 5.8 μVRMS | \(CFF = 1\) nF, 4.9 μVRMS | \(CFF = 10\) nF, 4.4 μVRMS | \(CFF = 100\) nF, 4.35 μVRMS |
| --- | --- | --- | --- | --- | --- |
| 1x10^1 | ~0.22 | ~0.22 | ~0.22 | ~0.22 | ~0.22 |
| 1x10^2 | ~0.08 | ~0.08 | ~0.08 | ~0.08 | ~0.08 |
| 1x10^3 | ~0.02 | ~0.02 | ~0.02 | ~0.02 | ~0.02 |
| 1x10^4 | ~0.02 | ~0.02 | ~0.018 | ~0.015 | ~0.015 |
| 1x10^5 | ~0.015 | ~0.015 | ~0.015 | ~0.015 | ~0.015 |
| 1x10^6 | ~0.0015 | ~0.0015 | ~0.0015 | ~0.0015 | ~0.0015 |
| 4x10^6 | ~0.0015 | ~0.0015 | ~0.0015 | ~0.0015 | ~0.0015 |
</details>

Figure 6-13. Output Noise vs Frequency and $\mathbf { C } _ { \mathsf { F F } }$

![](images/page_10_chart_body_10.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | Noise \((\mu V/\sqrt{Hz})\) :: CNR/SS = 10 nF, 11.7 \(\mu VRMS\) | Noise \((\mu V/\sqrt{Hz})\) :: CNR/SS = 100 nF, 7.7 \(\mu VRMS\) | Noise \((\mu V/\sqrt{Hz})\) :: CFF = CNR/SS = 100 nF, 6.0 \(\mu VRMS\) |
| --- | --- | --- | --- |
| 1x10^1 | ~1.5 | ~0.8 | ~0.8 |
| 1x10^2 | ~0.5 | ~0.3 | ~0.2 |
| 1x10^3 | ~0.1 | ~0.1 | ~0.05 |
| 1x10^4 | ~0.02 | ~0.02 | ~0.015 |
| 1x10^5 | ~0.015 | ~0.015 | ~0.015 |
| 4x10^6 | ~0.0015 | ~0.0015 | ~0.0015 |
</details>

Figure 6-14. Output Noise at 5-V Output

![](images/page_10_chart_body_12.jpg)

<details>
<summary>line</summary>

| Time (ms) | VEN (V) | VOUT, CNR/SS = 0 nF (V) | VOUT, CNR/SS = 10 nF (V) | VOUT, CNR/SS = 47 nF (V) | VOUT, CNR/SS = 100 nF (V) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 |
| 11 | ~1.1 | ~0.9 | ~0.88 | ~0.25 | ~0.1 |
| 15 | ~1.1 | ~0.9 | ~0.9 | ~0.88 | ~0.35 |
| 20 | ~1.1 | ~0.9 | ~0.9 | ~0.9 | ~0.6 |
| 25 | ~1.1 | ~0.9 | ~0.9 | ~0.9 | ~0.8 |
| 30 | ~1.1 | ~0.9 | ~0.9 | ~0.9 | ~0.88 |
| 35 | ~1.1 | ~0.9 | ~0.9 | ~0.9 | ~0.88 |
| 40 | ~1.1 | ~0.9 | ~0.9 | ~0.9 | ~0.88 |
| 45 | ~1.1 | ~0.9 | ~0.9 | ~0.9 | ~0.88 |
| 50 | ~1.1 | ~0.9 | ~0.9 | ~0.9 | ~0.88 |
</details>

Figure 6-15. Start-Up Waveform vs Time and C<sub>NR</sub>/SS

![](images/page_10_chart_body_14.jpg)

<details>
<summary>line</summary>

| Time (ms) | Output Current (A) | VOUT = 0.9 V (mV) | VOUT = 1.1 V (mV) | VOUT = 1.2 V (mV) | VOUT = 1.8 V (mV) |
| --- | --- | --- | --- | --- | --- |
| 0 | ~0.2 | ~0 | ~0 | ~0 | ~0 |
| 0.2 | ~3 | ~-25 | ~-15 | ~-10 | ~-5 |
| 0.5 | ~3 | ~5 | ~5 | ~5 | ~5 |
| 1.0 | ~3 | ~5 | ~5 | ~5 | ~5 |
| 1.2 | ~3 | ~5 | ~5 | ~5 | ~5 |
| 1.25 | ~0.2 | ~30 | ~30 | ~30 | ~30 |
| 1.5 | ~0.2 | ~5 | ~5 | ~5 | ~5 |
| 1.75 | ~0.2 | ~5 | ~5 | ~5 | ~5 |
</details>

Figure 6-16. Load Transient vs Time and $\mathbf { v _ { o u r } }$ With Bias

![](images/page_10_chart_body_16.jpg)

<details>
<summary>line</summary>

| Time (ms) | Output Current (A) | VOUT = 0.9 V (mV) | VOUT = 1.1 V (mV) |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| 0.25 | 0 | 0 | 0 |
| 0.25 | 3 | ~-10 | ~-10 |
| 1.25 | 3 | ~5 | ~5 |
| 1.25 | 0 | ~38 | ~38 |
| 2 | 0 | 0 | 0 |
</details>

Figure 6-17. Load Transient vs Time and $\mathbf { v _ { o u r } }$ Without Bias

![](images/page_10_chart_body_18.jpg)

<details>
<summary>line</summary>

| Time (ms) | VOUT, 0.5 \(A/\mu s\) (mV) | VOUT, 1 \(A/\mu s\) (mV) | VOUT, 2 \(A/\mu s\) (mV) |
| --- | --- | --- | --- |
| 0 | ~3 | ~3 | ~3 |
| 0.25 | ~3 | ~3 | ~-28 |
| 0.4 | ~5 | ~5 | ~5 |
| 0.8 | ~9 | ~9 | ~9 |
| 1.2 | ~9 | ~9 | ~9 |
| 1.22 | ~45 | ~45 | ~45 |
| 1.6 | ~5 | ~5 | ~5 |
| 2.0 | ~2 | ~2 | ~2 |
</details>

Figure 6-18. Load Transient vs Time and Slew Rate

## 6.8 Typical Characteristics: TPS7A8400A (continued)

at $\mathrm{T}_{\mathrm{A}}=25^{\circ} \mathrm{C}, \mathrm{V}_{\mathrm{IN}}=1.4 \mathrm{V}$ or $V_{IN} = V_{OUT(norm)} + 0.4V$ (w hichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 8   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I } } 0 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O } } { \mathsf { U } } { \mathsf { T } } } = 4 7 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N } } { \mathsf { R } } / { \mathsf { S } } { \mathsf { S } } } = 0$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_11_chart_body_8.jpg)

<details>
<summary>line</summary>

| Time \((\mu s)\) | VOUT, 100 mA to 3 A (mV) | VOUT, 500 mA to 3 A (mV) |
| --- | --- | --- |
| 0 | 0 | 0 |
| 25 | ~-30 | ~-20 |
| 50 | ~-2 | ~-1 |
| 75 | ~43 | ~26 |
| 100 | ~-11 | ~3 |
| 125 | ~1 | ~2 |
| 150 | ~1 | ~2 |
</details>

Figure 6-19. Load Transient vs Time and DC Load

![](images/page_11_chart_body_10.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-40{}^{\circ}C (\)mV) | \(0{}^{\circ}C (\)mV) | \(25{}^{\circ}C (\)mV) | \(85{}^{\circ}C (\)mV) | \(125{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- |
| 1.4 | ~145 | ~150 | ~145 | ~180 | ~205 |
| 2.2 | ~120 | ~125 | ~115 | ~140 | ~150 |
| 3.0 | ~125 | ~130 | ~120 | ~145 | ~160 |
| 4.0 | ~135 | ~140 | ~135 | ~160 | ~175 |
| 5.0 | ~160 | ~165 | ~160 | ~190 | ~210 |
| 6.0 | ~330 | ~330 | ~330 | ~330 | ~330 |
</details>

Figure 6-20. Dropout Voltage vs $\mathbf { v } _ { \mathbf { W } }$ Without Bias

![](images/page_11_chart_body_12.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-40{}^{\circ}C (\)mV) | \(0{}^{\circ}C (\)mV) | \(25{}^{\circ}C (\)mV) | \(85{}^{\circ}C (\)mV) | \(125{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- |
| 1.2 | ~117 | ~116 | ~113 | ~133 | ~143 |
| 2.0 | ~120 | ~121 | ~116 | ~137 | ~150 |
| 3.0 | ~125 | ~127 | ~122 | ~145 | ~160 |
| 4.0 | ~135 | ~138 | ~133 | ~160 | ~175 |
| 5.0 | ~155 | ~160 | ~155 | ~190 | ~208 |
| 6.0 | ~315 | ~315 | ~315 | ~315 | ~315 |
</details>

Figure 6-21. Dropout Voltage vs $\mathbf { v } _ { \mathbf { W } }$ With Bias

![](images/page_11_chart_body_14.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-40{}^{\circ}C (\)mV) | \(0{}^{\circ}C (\)mV) | \(25{}^{\circ}C (\)mV) | \(85{}^{\circ}C (\)mV) | \(125{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0.3 | ~15 | ~16 | ~17 | ~19 | ~21 |
| 0.6 | ~30 | ~32 | ~34 | ~38 | ~42 |
| 0.9 | ~45 | ~47 | ~50 | ~58 | ~65 |
| 1.2 | ~60 | ~63 | ~70 | ~78 | ~85 |
| 1.5 | ~75 | ~80 | ~88 | ~98 | ~105 |
| 1.8 | ~90 | ~98 | ~108 | ~120 | ~128 |
| 2.1 | ~105 | ~115 | ~128 | ~142 | ~150 |
| 2.4 | ~120 | ~132 | ~148 | ~165 | ~172 |
| 2.7 | ~135 | ~148 | ~168 | ~188 | ~195 |
| 3.0 | ~145 | ~155 | ~180 | ~205 | ~210 |
</details>

Figure 6-22. Dropout Voltage vs $\mathbf { l o v r }$ Without Bias

![](images/page_11_chart_body_16.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-40{}^{\circ}C (\)mV) | \(0{}^{\circ}C (\)mV) | \(25{}^{\circ}C (\)mV) | \(85{}^{\circ}C (\)mV) | \(125{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0.3 | ~12 | ~12 | ~12 | ~12 | ~12 |
| 0.6 | ~24 | ~24 | ~24 | ~24 | ~24 |
| 0.9 | ~36 | ~36 | ~36 | ~36 | ~36 |
| 1.2 | ~48 | ~48 | ~48 | ~48 | ~48 |
| 1.5 | ~60 | ~60 | ~60 | ~60 | ~60 |
| 1.8 | ~72 | ~72 | ~72 | ~72 | ~72 |
| 2.1 | ~84 | ~84 | ~84 | ~84 | ~84 |
| 2.4 | ~96 | ~96 | ~96 | ~96 | ~96 |
| 2.7 | ~108 | ~108 | ~108 | ~108 | ~108 |
| 3.0 | ~118 | ~118 | ~118 | ~130 | ~142 |
</details>

Figure 6-23. Dropout Voltage vs $\mathbf { l o v r }$ With Bias

![](images/page_11_chart_body_18.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-40{}^{\circ}C (\)mV) | \(0{}^{\circ}C (\)mV) | \(25{}^{\circ}C (\)mV) | \(85{}^{\circ}C (\)mV) | \(125{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0.3 | ~18 | ~20 | ~21 | ~22 | ~23 |
| 0.6 | ~38 | ~40 | ~42 | ~45 | ~48 |
| 0.9 | ~58 | ~60 | ~62 | ~68 | ~72 |
| 1.2 | ~78 | ~80 | ~82 | ~90 | ~95 |
| 1.5 | ~98 | ~100 | ~102 | ~115 | ~125 |
| 1.8 | ~118 | ~120 | ~122 | ~140 | ~150 |
| 2.1 | ~138 | ~140 | ~142 | ~165 | ~175 |
| 2.4 | ~158 | ~160 | ~162 | ~190 | ~200 |
| 2.7 | ~178 | ~180 | ~182 | ~215 | ~225 |
| 3.0 | ~198 | ~200 | ~202 | ~240 | ~250 |
</details>

Figure 6-24. Dropout Voltage vs I<sub>OUT</sub> (High $\mathbf { v } _ { \mathsf { M } } )$

## 6.8 Typical Characteristics: TPS7A8400A (continued)

at $\mathsf{T}_{\mathsf{A}} = 25^{\circ} \mathsf{C}, \mathsf{V}_{\mathsf{IN}} = 1.4 \lor \mathsf{or} \mathsf{V}_{\mathsf{IN}} = \mathsf{V}_{\mathsf{OUT(norm)}} + 0.4 \lor$ (w hichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 8   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I } } 0 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O } } { \mathsf { U } } { \mathsf { T } } } = 4 7 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N } } { \mathsf { R } } / { \mathsf { S } } { \mathsf { S } } } = 0$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_12_chart_body_8.jpg)

<details>
<summary>line</summary>

| Output Voltage (V) | \(-40{}^{\circ}C\) (%) | \(0{}^{\circ}C (%)\) | \(25{}^{\circ}C (%)\) | \(85{}^{\circ}C (%)\) | \(125{}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- |
| 0.75 | ~-0.063 | ~-0.023 | ~0.014 | ~0.028 | ~0.068 |
| 1.5 | ~-0.061 | ~-0.031 | ~0.001 | ~0.014 | ~0.044 |
| 2.5 | ~-0.059 | ~-0.041 | ~-0.018 | ~-0.008 | ~0.012 |
| 3.3 | ~-0.057 | ~-0.048 | ~-0.035 | ~-0.021 | ~-0.019 |
| 4.0 | ~-0.061 | ~-0.049 | ~-0.037 | ~-0.026 | ~-0.017 |
| 5.0 | ~-0.042 | ~-0.031 | ~-0.021 | ~-0.017 | ~-0.011 |
</details>

Figure 6-25. Load Regulation vs $\mathbf { v _ { o u r } }$

![](images/page_12_chart_body_10.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-40{}^{\circ}C (%)\) | \(0{}^{\circ}C (%)\) | \(25{}^{\circ}C (%)\) | \(85{}^{\circ}C (%)\) | \(125{}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0.6 | ~-0.01 | ~-0.005 | ~0.01 | ~0.03 | ~0.05 |
| 1.2 | ~-0.025 | ~-0.01 | ~0.015 | ~0.035 | ~0.06 |
| 1.8 | ~-0.04 | ~-0.02 | ~0.015 | ~0.035 | ~0.07 |
| 2.4 | ~-0.05 | ~-0.02 | ~0.015 | ~0.04 | ~0.08 |
| 3 | ~-0.06 | ~-0.025 | ~0.015 | ~0.045 | ~0.09 |
</details>

Figure 6-26. Load Regulation vs $\mathbf { l o v r }$

![](images/page_12_chart_body_12.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-40{}^{\circ}C (%)\) | \(0{}^{\circ}C (%)\) | \(25{}^{\circ}C (%)\) | \(85{}^{\circ}C (%)\) | \(125{}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0.6 | ~-0.008 | ~0.001 | ~0.002 | ~0.004 | ~0.011 |
| 1.2 | ~-0.017 | ~-0.011 | ~-0.009 | ~-0.001 | ~0.004 |
| 1.8 | ~-0.031 | ~-0.022 | ~-0.015 | ~-0.011 | ~-0.001 |
| 2.4 | ~-0.043 | ~-0.033 | ~-0.023 | ~-0.016 | ~-0.006 |
| 3 | ~-0.055 | ~-0.044 | ~-0.031 | ~-0.021 | ~-0.011 |
</details>

Figure 6-27. Load Regulation vs I<sub>OUT</sub> (3.3-V Output)

![](images/page_12_chart_body_14.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-40{}^{\circ}C (%)\) | \(0{}^{\circ}C (%)\) | \(25{}^{\circ}C (%)\) | \(85{}^{\circ}C (%)\) | \(125{}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0.6 | ~-0.001 | ~0.003 | ~0.005 | ~0.007 | ~0.009 |
| 1.2 | ~-0.011 | ~-0.006 | ~-0.001 | ~0.003 | ~0.005 |
| 1.8 | ~-0.021 | ~-0.014 | ~-0.007 | ~-0.002 | ~0.001 |
| 2.4 | ~-0.031 | ~-0.022 | ~-0.013 | ~-0.006 | ~-0.003 |
| 3 | ~-0.037 | ~-0.028 | ~-0.017 | ~-0.010 | ~-0.005 |
</details>

Figure 6-28. Load Regulation vs I<sub>OUT</sub> (5-V Output)

![](images/page_12_chart_body_16.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-40{}^{\circ}C (%)\) | \(0{}^{\circ}C (%)\) | \(25{}^{\circ}C (%)\) | \(85{}^{\circ}C (%)\) | \(125{}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- |
| 1.5 | 0 | 0 | 0 | 0 | 0 |
| 2 | ~-0.005 | ~-0.006 | ~-0.007 | ~-0.044 | ~-0.067 |
| 3 | ~-0.012 | ~-0.013 | ~-0.014 | ~-0.052 | ~-0.075 |
| 6.5 | ~-0.016 | ~-0.017 | ~-0.019 | ~-0.059 | ~-0.083 |
</details>

Figure 6-29. Line Regulation vs $\mathbf { v } _ { \mathbb { M } }$

![](images/page_12_chart_body_18.jpg)

<details>
<summary>line</summary>

| Bias Voltage (V) | \(-40{}^{\circ}C (\)ppm) | \(0{}^{\circ}C (\)ppm) | \(25{}^{\circ}C (\)ppm) | \(85{}^{\circ}C (\)ppm) | \(125{}^{\circ}C (\)ppm) |
| --- | --- | --- | --- | --- | --- |
| 3 | ~5 | 0 | 0 | 0 | 0 |
| 3.5 | ~3 | ~-5 | ~-7 | ~-12 | ~-20 |
| 4 | 0 | ~-10 | ~-13 | ~-20 | ~-33 |
| 4.5 | ~-3 | ~-15 | ~-19 | ~-30 | ~-46 |
| 5 | ~-6 | ~-19 | ~-24 | ~-36 | ~-58 |
| 5.5 | ~-12 | ~-23 | ~-27 | ~-45 | ~-68 |
| 6 | ~-15 | ~-30 | ~-35 | ~-53 | ~-76 |
| 6.5 | ~-20 | ~-38 | ~-44 | ~-64 | ~-90 |
</details>

Figure 6-30. Line Regulation With Bias

## 6.8 Typical Characteristics: TPS7A8400A (continued)

at $\mathrm{T}_{\mathrm{A}}=25^{\circ} \mathrm{C}, \mathrm{V}_{\mathrm{IN}}=1.4 \mathrm{V}$ or $V_{IN} = V_{OUT(norm)} + 0.4V$ (w hichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 8   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I O } } \; { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O U T } } } = 4 7 \; { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N R } } / { \mathsf { S S } } } = 0$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_13_chart_body_8.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-40{}^{\circ}C (\)ppm) | \(0{}^{\circ}C (\)ppm) | \(25{}^{\circ}C (\)ppm) | \(85{}^{\circ}C (\)ppm) | \(125{}^{\circ}C (\)ppm) |
| --- | --- | --- | --- | --- | --- |
| 5.25 | 0 | 0 | 0 | 0 | 0 |
| 5.3 | ~-9 | ~-22 | ~-22 | ~-16 | ~-10 |
| 5.5 | ~-11 | ~-29 | ~-30 | ~-27 | ~-18 |
| 6.0 | ~-14 | ~-37 | ~-40 | ~-38 | ~-31 |
| 6.5 | ~-24 | ~-48 | ~-51 | ~-51 | ~-41 |
</details>

Figure 6-31. Line Regulation vs $\mathbf { v } _ { \mathbf { W } }$ (5-V Output)

![](images/page_13_chart_body_10.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-40{}^{\circ}C (\)mA) | \(0{}^{\circ}C (\)mA) | \(25{}^{\circ}C (\)mA) | \(85{}^{\circ}C (\)mA) | \(125{}^{\circ}C (\)mA) |
| --- | --- | --- | --- | --- | --- |
| 1.4 | ~2.0 | ~2.3 | ~2.45 | ~2.5 | ~2.55 |
| 2.0 | ~2.15 | ~2.48 | ~2.65 | ~2.85 | ~2.9 |
| 3.0 | ~2.25 | ~2.6 | ~2.78 | ~3.0 | ~3.1 |
| 6.5 | ~2.35 | ~2.68 | ~2.85 | ~3.1 | ~3.18 |
</details>

Figure 6-32. Ground Pin Current vs $\mathbf { v } _ { \mathbf { W } }$

![](images/page_13_chart_body_12.jpg)

<details>
<summary>line</summary>

| Bias Voltage (V) | \(-40{}^{\circ}C (\)mA) | \(0{}^{\circ}C (\)mA) | \(25{}^{\circ}C (\)mA) | \(85{}^{\circ}C (\)mA) | \(125{}^{\circ}C (\)mA) |
| --- | --- | --- | --- | --- | --- |
| 3 | ~1.48 | ~1.61 | ~1.72 | ~2.02 | ~2.30 |
| 3.5 | ~1.48 | ~1.61 | ~1.72 | ~2.02 | ~2.31 |
| 4 | ~1.48 | ~1.61 | ~1.72 | ~2.02 | ~2.32 |
| 4.5 | ~1.48 | ~1.61 | ~1.72 | ~2.01 | ~2.33 |
| 5 | ~1.48 | ~1.61 | ~1.72 | ~2.01 | ~2.33 |
| 5.5 | ~1.48 | ~1.61 | ~1.72 | ~2.01 | ~2.34 |
| 6 | ~1.48 | ~1.61 | ~1.72 | ~2.01 | ~2.34 |
| 6.5 | ~1.48 | ~1.61 | ~1.72 | ~2.01 | ~2.35 |
</details>

Figure 6-33. Bias Pin Current vs Bias Voltage

![](images/page_13_chart_body_14.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-40{}^{\circ}C (\mu A)\) | \(0{}^{\circ}C (\mu A)\) | \(25{}^{\circ}C (\mu A)\) | \(85{}^{\circ}C (\mu A)\) | \(125{}^{\circ}C (\mu A)\) |
| --- | --- | --- | --- | --- | --- |
| 1.5 | ~0.3 | ~0.4 | ~0.5 | ~1.0 | ~2.5 |
| 2.0 | ~0.4 | ~0.5 | ~0.6 | ~1.2 | ~2.8 |
| 2.5 | ~0.5 | ~0.6 | ~0.7 | ~1.3 | ~3.0 |
| 3.0 | ~0.6 | ~0.7 | ~0.8 | ~1.4 | ~3.2 |
| 3.5 | ~0.7 | ~0.8 | ~0.9 | ~1.5 | ~3.4 |
| 4.0 | ~0.8 | ~0.9 | ~1.0 | ~1.6 | ~3.6 |
| 4.5 | ~0.9 | ~1.0 | ~1.1 | ~1.8 | ~3.8 |
| 5.0 | ~1.0 | ~1.1 | ~1.2 | ~1.9 | ~3.9 |
| 5.5 | ~1.1 | ~1.2 | ~1.3 | ~2.0 | ~4.0 |
| 6.0 | ~1.1 | ~1.2 | ~1.3 | ~2.1 | ~4.1 |
| 6.5 | ~1.0 | ~1.1 | ~1.2 | ~2.0 | ~4.0 |
</details>

Figure 6-34. Shutdown Current vs $\mathbf { v } _ { \mathbb { M } }$

![](images/page_13_chart_body_16.jpg)

<details>
<summary>line</summary>

| Bias Voltage (V) | \(-40{}^{\circ}C (\mu A)\) | \(0{}^{\circ}C (\mu A)\) | \(25{}^{\circ}C (\mu A)\) | \(85{}^{\circ}C (\mu A)\) | \(125{}^{\circ}C (\mu A)\) |
| --- | --- | --- | --- | --- | --- |
| 3.0 | ~0.6 | ~0.7 | ~0.9 | ~1.5 | ~3.0 |
| 3.5 | ~0.7 | ~0.8 | ~1.0 | ~1.6 | ~3.2 |
| 4.0 | ~0.8 | ~0.9 | ~1.1 | ~1.7 | ~3.4 |
| 4.5 | ~0.9 | ~1.0 | ~1.2 | ~1.8 | ~3.6 |
| 5.0 | ~1.0 | ~1.1 | ~1.3 | ~2.0 | ~3.8 |
| 5.5 | ~1.1 | ~1.2 | ~1.4 | ~2.1 | ~3.9 |
| 6.0 | ~1.2 | ~1.3 | ~1.5 | ~2.2 | ~4.0 |
| 6.5 | ~1.3 | ~1.4 | ~1.6 | ~2.3 | ~4.2 |
</details>

Figure 6-35. Shutdown Current vs Bias Voltage

![](images/page_13_chart_body_18.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-40{}^{\circ}C (\mu A)\) | \(0{}^{\circ}C (\mu A)\) | \(25{}^{\circ}C (\mu A)\) | \(85{}^{\circ}C (\mu A)\) | \(125{}^{\circ}C (\mu A)\) |
| --- | --- | --- | --- | --- | --- |
| 1.5 | ~5.2 | ~5.45 | ~5.65 | ~6.25 | ~6.85 |
| 2.0 | ~5.35 | ~5.55 | ~5.75 | ~6.4 | ~6.95 |
| 2.5 | ~5.45 | ~5.65 | ~5.85 | ~6.45 | ~7.0 |
| 3.0 | ~5.5 | ~5.75 | ~5.9 | ~6.55 | ~7.1 |
| 3.5 | ~5.55 | ~5.8 | ~5.95 | ~6.6 | ~7.15 |
| 4.0 | ~5.6 | ~5.85 | ~6.0 | ~6.65 | ~7.2 |
| 4.5 | ~5.65 | ~5.9 | ~6.05 | ~6.7 | ~7.25 |
| 5.0 | ~5.7 | ~5.95 | ~6.1 | ~6.75 | ~7.3 |
| 5.5 | ~5.75 | ~6.0 | ~6.15 | ~6.8 | ~7.35 |
| 6.0 | ~5.8 | ~6.05 | ~6.2 | ~6.85 | ~7.4 |
| 6.5 | ~5.85 | ~6.1 | ~6.25 | ~6.9 | ~7.45 |
</details>

Figure 6-36. $I _ { \sf N R I S S }$ Current vs $\mathbf { v } _ { \mathbb { M } }$

## 6.8 Typical Characteristics: TPS7A8400A (continued)

at $\mathrm{T}_{\mathrm{A}}=25^{\circ} \mathrm{C}, \mathrm{V}_{\mathrm{IN}}=1.4 \mathrm{V}$ or $V_{IN} = V_{OUT(norm)} + 0.4V$ (w hichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 8   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I } } 0 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O } } { \mathsf { U } } { \mathsf { T } } } = 4 7 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N } } { \mathsf { R } } / { \mathsf { S } } { \mathsf { S } } } = 0$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_14_chart_body_8.jpg)

<details>
<summary>line</summary>

| Temperature \(({}^{\circ}C)\) | V_UVLO2(IN) w/o BIAS, Rising (V) | V_UVLO2(IN) w/o BIAS, Falling (V) | V_UVLO1(IN) w/ BIAS, Rising (V) | V_UVLO1(IN) w/ BIAS, Falling (V) |
| --- | --- | --- | --- | --- |
| -40 | ~1.27 | ~1.08 | ~1.05 | ~0.75 |
| 0 | ~1.29 | ~1.07 | ~1.03 | ~0.73 |
| 40 | ~1.31 | ~1.06 | ~0.98 | ~0.69 |
| 80 | ~1.33 | ~1.04 | ~0.89 | ~0.63 |
| 120 | ~1.35 | ~1.02 | ~0.85 | ~0.60 |
</details>

Figure 6-37. $\mathbf { v } _ { \mathbb { M } }$ UVLO vs Temperature

![](images/page_14_chart_body_10.jpg)

<details>
<summary>line</summary>

| Temperature \(({}^{\circ}C)\) | V_UVLO(BIAS), Rising (V) | V_UVLO(BIAS), Falling (V) |
| --- | --- | --- |
| -40 | ~2.82 | ~2.53 |
| 120 | ~2.85 | ~2.56 |
</details>

Figure 6-38. $\mathbf { v _ { B l A s } }$ UVLO vs Temperature

![](images/page_14_chart_body_12.jpg)

<details>
<summary>line</summary>

| Temperature \(({}^{\circ}C)\) | VIH(EN), VIN = 1.4 V (V) | VIH(EN), VIN = 6.5 V (V) | VIL(EN), VIN = 1.4 V (V) | VIL(EN), VIN = 6.5 V (V) |
| --- | --- | --- | --- | --- |
| -40 | ~0.83 | ~0.83 | ~0.73 | ~0.73 |
| 0 | ~0.815 | ~0.815 | ~0.70 | ~0.70 |
| 40 | ~0.795 | ~0.795 | ~0.67 | ~0.67 |
| 80 | ~0.77 | ~0.77 | ~0.635 | ~0.635 |
| 120 | ~0.74 | ~0.745 | ~0.60 | ~0.60 |
</details>

Figure 6-39. Enable Threshold vs Temperature

![](images/page_14_chart_body_14.jpg)

<details>
<summary>line</summary>

| PG Current Sink (mA) | \(-40{}^{\circ}C (V)\) | \(0{}^{\circ}C (V)\) | \(25{}^{\circ}C (V)\) | \(85{}^{\circ}C (V)\) | \(125{}^{\circ}C (V)\) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | ~0.15 | ~0.16 | ~0.17 | ~0.18 | ~0.19 |
| 2 | ~0.30 | ~0.32 | ~0.33 | ~0.35 | ~0.37 |
| 3 | ~0.45 | ~0.47 | ~0.49 | ~0.53 | ~0.58 |
</details>

Figure 6-40. PG Voltage vs PG Current Sink

![](images/page_14_chart_body_16.jpg)

<details>
<summary>line</summary>

| PG Current Sink (mA) | \(-40{}^{\circ}C (V)\) | \(0{}^{\circ}C (V)\) | \(25{}^{\circ}C (V)\) | \(85{}^{\circ}C (V)\) | \(125{}^{\circ}C (V)\) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 0.5 | ~0.07 | ~0.07 | ~0.07 | ~0.07 | ~0.07 |
| 1.0 | ~0.13 | ~0.13 | ~0.13 | ~0.13 | ~0.13 |
| 1.5 | ~0.19 | ~0.19 | ~0.19 | ~0.19 | ~0.19 |
| 2.0 | ~0.25 | ~0.25 | ~0.25 | ~0.25 | ~0.25 |
| 2.5 | ~0.31 | ~0.31 | ~0.31 | ~0.31 | ~0.31 |
| 3.0 | ~0.36 | ~0.36 | ~0.36 | ~0.36 | ~0.36 |
</details>

Figure 6-41. PG Voltage vs PG Current Sink

![](images/page_14_chart_body_18.jpg)

<details>
<summary>line</summary>

| Temperature \(({}^{\circ}C)\) | VIT(PG) Rising, VIN = 1.4 V | VIT(PG) Rising, VIN = 6.5 V | VIT(PG) Falling, VIN = 1.4 V | VIT(PG) Falling, VIN = 6.5 V |
| --- | --- | --- | --- | --- |
| -40 | ~89.32 | ~89.01 | ~88.27 | ~87.97 |
| 0 | ~89.35 | ~88.98 | ~88.33 | ~87.97 |
| 25 | ~89.37 | ~88.94 | ~88.38 | ~87.96 |
| 50 | ~89.40 | ~88.89 | ~88.42 | ~87.93 |
| 75 | ~89.42 | ~88.84 | ~88.47 | ~87.90 |
| 100 | ~89.45 | ~88.85 | ~88.53 | ~87.94 |
| 125 | ~89.51 | ~88.87 | ~88.61 | ~87.99 |
</details>

Figure 6-42. PG Threshold vs Temperature

## 6.9 Typical Characteristics: TPS7A8401A

at $\mathsf{T}_{\mathsf{A}} = 25^{\circ}\mathsf{C}, \mathsf{V}_{\mathsf{IN}} = 1.4\mathsf{V}\mathsf{or}\mathsf{V}_{\mathsf{IN}} = \mathsf{V}_{\mathsf{OUT(norm)}} + 0.4\mathsf{V}$ (whichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 5   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = $\mathsf { = 1 0 \mu F , C _ { O U T } = 4 7 \mu F , C _ { N R / S S } = 0 }$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_15_chart_body_8.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | IOUT=0.1 A (dB) | IOUT=0.5 A (dB) | IOUT=1 A (dB) | IOUT=2 A (dB) | IOUT=3 A (dB) |
| --- | --- | --- | --- | --- | --- |
| 10 | ~74 | ~76 | ~78 | ~79 | ~71 |
| 100 | ~75 | ~76 | ~76 | ~75 | ~72 |
| 1k | ~72 | ~73 | ~72 | ~71 | ~68 |
| 10k | ~63 | ~64 | ~62 | ~60 | ~55 |
| 100k | ~50 | ~48 | ~46 | ~42 | ~38 |
| 1M | ~45 | ~44 | ~43 | ~40 | ~38 |
| 10M | ~14 | ~14 | ~13 | ~12 | ~12 |
</details>

Figure 6-43. PSRR vs Frequency and I<sub>OUT</sub>

![](images/page_15_chart_body_10.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VIN=1.10 V (dB) | VIN=1.15 V (dB) | VIN=1.20 V (dB) | VIN=1.25 V (dB) | VIN=1.30 V (dB) | VIN=1.35 V (dB) | VIN=1.40 V (dB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10 | ~70 | ~70 | ~68 | ~68 | ~70 | ~70 | ~78 |
| 1k | ~65 | ~65 | ~64 | ~64 | ~66 | ~66 | ~68 |
| 10k | ~52 | ~53 | ~54 | ~55 | ~57 | ~58 | ~60 |
| 100k | ~40 | ~41 | ~42 | ~43 | ~45 | ~46 | ~48 |
| 300k | ~37 | ~39 | ~40 | ~41 | ~43 | ~44 | ~46 |
| 1M | — | — | — | — | — | — | ~30 |
| 10M | — | — | — | — | — | — | ~12 |
</details>

Figure 6-44. PSRR vs Frequency and $\mathbf { v } _ { \mathbf { W } }$ With Bias

![](images/page_15_chart_body_12.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VBIAS=0 V (dB) | VBIAS=3 V (dB) | VBIAS=5 V (dB) | VBIAS=6.5 V (dB) |
| --- | --- | --- | --- | --- |
| 10 | ~52 | ~70 | ~72 | ~72 |
| 100 | ~52 | ~74 | ~74 | ~74 |
| 1k | ~50 | ~72 | ~72 | ~72 |
| 10k | ~40 | ~64 | ~64 | ~64 |
| 100k | ~28 | ~48 | ~48 | ~48 |
| 1M | ~35 | ~35 | ~35 | ~35 |
| 10M | ~12 | ~12 | ~12 | ~12 |
</details>

Figure 6-45. PSRR vs Frequency and $\mathbf { v _ { B l A s } }$

![](images/page_15_chart_body_14.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | 1.10 V (VBias = 5V) | 1.20 V (VBias = 5V) | 1.40 V (VBias = 0V) | 1.40 V (VBias = 5V) | 2.50 V (VBias = 0V) | 5.0 V (VBias = 0V) |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | ~73 | ~73 | ~52 | ~73 | ~73 | ~73 |
| 100 | ~76 | ~78 | ~52 | ~74 | ~73 | ~73 |
| 1k | ~72 | ~72 | ~50 | ~72 | ~72 | ~72 |
| 10k | ~64 | ~64 | ~40 | ~64 | ~64 | ~68 |
| 100k | ~50 | ~48 | ~28 | ~50 | ~52 | ~56 |
| 1M | ~30 | ~30 | ~30 | ~30 | ~30 | ~30 |
| 10M | ~14 | ~14 | ~14 | ~14 | ~14 | ~14 |
</details>

Figure 6-46. PSRR vs Frequency and $\mathbf { v } _ { \mathbb { M } }$

![](images/page_15_chart_body_16.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VOUT=0.5 V (dB) | VOUT=0.9 V (dB) | VOUT=1.1 V (dB) | VOUT=1.2 V (dB) | VOUT=1.5 V (dB) | VOUT=1.8 V (dB) | VOUT=2.5 V (dB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10 | ~71 | ~66 | ~63 | ~62 | ~61 | ~60 | ~56 |
| 100 | ~72 | ~61 | ~58 | ~57 | ~56 | ~55 | ~48 |
| 1k | ~65 | ~48 | ~44 | ~42 | ~41 | ~40 | ~33 |
| 10k | ~52 | ~33 | ~32 | ~31 | ~30 | ~30 | ~29 |
| 100k | ~38 | ~20 | ~19 | ~18 | ~18 | ~18 | ~18 |
| 500k | ~53 | ~42 | ~42 | ~42 | ~42 | ~42 | ~42 |
| 1M | ~12 | ~10 | ~10 | ~10 | ~10 | ~10 | ~10 |
| 10M | ~12 | ~10 | ~10 | ~10 | ~10 | ~10 | ~10 |
</details>

Figure 6-47. PSRR vs Frequency and $\mathbf { v _ { o u r } }$ With Bias

![](images/page_15_chart_body_18.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | VIN=3.60 V (dB) | VIN=3.65 V (dB) | VIN=3.70 V (dB) | VIN=3.75 V (dB) | VIN=3.80 V (dB) | VIN=3.85 V (dB) | VIN=3.90 V (dB) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 10 | ~54 | ~54 | ~54 | ~54 | ~54 | ~54 | ~54 |
| 100 | ~48 | ~52 | ~54 | ~56 | ~58 | ~60 | ~62 |
| 1k | ~30 | ~34 | ~38 | ~42 | ~46 | ~48 | ~50 |
| 10k | ~28 | ~32 | ~36 | ~40 | ~44 | ~46 | ~48 |
| 100k | ~18 | ~22 | ~26 | ~30 | ~34 | ~36 | ~38 |
| 500k | ~16 | ~20 | ~24 | ~28 | ~32 | ~34 | ~36 |
| 1M | ~32 | ~36 | ~40 | ~44 | ~48 | ~52 | ~55 |
| 10M | ~10 | ~10 | ~10 | ~10 | ~10 | ~10 | ~10 |
</details>

Figure 6-48. PSRR vs Frequency and $\mathbf { v } _ { \mathbb { M } }$ $\mathrm{V}_{\mathrm{OUT}}=3.3\mathrm{~V}$

## 6.9 Typical Characteristics: TPS7A8401A (continued)

at $\mathsf{T}_{\mathsf{A}} = 25^{\circ} \mathsf{C}, \mathsf{V}_{\mathsf{IN}} = 1.4 \lor \mathsf{or} \mathsf{V}_{\mathsf{IN}} = \mathsf{V}_{\mathsf{OUT(norm)}} + 0.4 \lor$ (whichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 5   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I } } 0 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O } } { \mathsf { U } } { \mathsf { T } } } = 4 7 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N } } { \mathsf { R } } / { \mathsf { S } } { \mathsf { S } } } = 0$ nF, no C<sub>FF</sub>, and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_16_chart_body_8.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | \(47 \mu F (PSRR\) dB) | \(67 \mu F (PSRR\) dB) | \(100 \mu F (PSRR\) dB) | \(200 \mu F (PSRR\) dB) | \(500 \mu F (PSRR\) dB) |
| --- | --- | --- | --- | --- | --- |
| 10 | ~63 | ~64 | ~66 | ~67 | ~68 |
| 100 | ~65 | ~65 | ~65 | ~66 | ~66 |
| 1k | ~52 | ~52 | ~52 | ~52 | ~52 |
| 10k | ~41 | ~41 | ~41 | ~41 | ~41 |
| 100k | ~30 | ~30 | ~29 | ~30 | ~38 |
| 500k | ~27 | ~27 | ~38 | ~38 | ~38 |
| 1M | ~35 | ~35 | ~35 | ~35 | ~35 |
| 10M | ~10 | ~10 | ~10 | ~10 | ~10 |
</details>

Figure 6-49. PSRR vs Frequency and $\mathbf { c _ { o u r } }$

![](images/page_16_chart_body_10.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | 5.45 V (dB) | 5.50 V (dB) | 5.55 V (dB) | 5.60 V (dB) | 5.65 V (dB) | 5.70 V (dB) | 5.75 V (dB) | 5.80 V (dB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 10 | ~51 | ~52 | ~53 | ~54 | ~54 | ~54 | ~54 | ~54 |
| 100 | ~44 | ~48 | ~49 | ~50 | ~51 | ~52 | ~53 | ~54 |
| 1k | ~38 | ~41 | ~43 | ~44 | ~46 | ~47 | ~48 | ~50 |
| 10k | ~37 | ~39 | ~41 | ~42 | ~44 | ~45 | ~46 | ~48 |
| 100k | ~28 | ~31 | ~33 | ~35 | ~37 | ~38 | ~39 | ~41 |
| 1M | ~24 | ~27 | ~29 | ~31 | ~33 | ~34 | ~35 | ~37 |
| 10M | ~11 | ~11 | ~11 | ~11 | ~11 | ~11 | ~11 | ~11 |
</details>

Figure 6-50. PSRR vs Frequency and $\mathbf { v } _ { \mathbb { M } }$ $V_{\mathrm{OUT}} = 5V$

![](images/page_16_chart_body_12.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | IOUT=0.1 A (PSRR dB) | IOUT=0.5 A (PSRR dB) | IOUT=1 A (PSRR dB) | IOUT=2 A (PSRR dB) | IOUT=2.5 A (PSRR dB) | IOUT=3 A (PSRR dB) |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | ~67 | ~64 | ~62 | ~55 | ~54 | ~53 |
| 100 | ~64 | ~63 | ~61 | ~56 | ~53 | ~48 |
| 1k | ~60 | ~59 | ~56 | ~48 | ~45 | ~41 |
| 10k | ~59 | ~58 | ~54 | ~47 | ~44 | ~40 |
| 100k | ~46 | ~45 | ~42 | ~36 | ~33 | ~30 |
| 1M | ~30 | ~30 | ~30 | ~30 | ~30 | ~30 |
| 10M | ~14 | ~14 | ~14 | ~12 | ~12 | ~12 |
</details>

Figure 6-51. PSRR vs Frequency and I<sub>OUT</sub> $V_{\mathrm{OUT}} = 5V$

![](images/page_16_chart_body_14.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | PSRR (dB)::VBIAS=3 V | PSRR (dB)::VBIAS=5 V | PSRR (dB)::VBIAS=6.5 V |
| --- | --- | --- | --- |
| 10 | ~70 | ~62 | ~61 |
| 1k | ~66 | ~66 | ~66 |
| 10k | ~68 | ~69 | ~69 |
| 100k | ~74 | ~75 | ~74 |
| 1M | ~66 | ~66 | ~66 |
| 10M | ~75 | ~75 | ~75 |
</details>

Figure 6-52. V<sub>BIAS</sub> PSRR vs Frequency

![](images/page_16_chart_body_16.jpg)

<details>
<summary>line</summary>

| Output Voltage (V) | IOUT::1 A (µVRMS) | IOUT::2 A (µVRMS) | IOUT::3 A (µVRMS) |
| --- | --- | --- | --- |
| 0.5 | ~4.9 | ~4.8 | ~4.7 |
| 1.0 | ~5.6 | ~5.5 | ~5.4 |
| 1.5 | ~6.6 | ~6.6 | ~6.6 |
| 2.0 | ~7.7 | ~7.7 | ~7.7 |
| 2.5 | ~8.7 | ~8.7 | ~8.8 |
| 3.0 | ~9.8 | ~9.8 | ~10.0 |
| 3.5 | ~10.9 | ~10.9 | ~11.1 |
| 4.0 | ~12.0 | ~12.1 | ~12.2 |
| 4.5 | ~13.0 | ~13.3 | ~13.4 |
| 5.0 | ~13.9 | ~14.6 | ~14.3 |
</details>

Figure 6-53. Output Voltage Noise vs $\mathbf { v _ { o u r } }$

![](images/page_16_chart_body_18.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | 0.5 V (µV/RMS) | 0.7 V (µV/RMS) | 0.8 V (µV/RMS) | 1.5 V (µV/RMS) | 3.3 V (µV/RMS) | 5.0 V (µV/RMS) |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | ~0.25 | ~0.25 | ~0.4 | ~0.6 | ~1.5 | ~2.0 |
| 100 | ~0.08 | ~0.09 | ~0.12 | ~0.25 | ~0.6 | ~0.8 |
| 1k | ~0.02 | ~0.025 | ~0.03 | ~0.06 | ~0.15 | ~0.25 |
| 10k | ~0.015 | ~0.018 | ~0.02 | ~0.025 | ~0.04 | ~0.06 |
| 100k | ~0.015 | ~0.018 | ~0.018 | ~0.018 | ~0.025 | ~0.03 |
| 1M | ~0.003 | ~0.003 | ~0.003 | ~0.003 | ~0.003 | ~0.003 |
| 10M | ~0.004 | ~0.004 | ~0.004 | ~0.004 | ~0.004 | ~0.004 |
</details>

Figure 6-54. Output Noise vs Frequency and $\mathbf { v _ { o u r } }$

## 6.9 Typical Characteristics: TPS7A8401A (continued)

at $\mathsf{T}_{\mathsf{A}} = 25^{\circ} \mathsf{C}, \mathsf{V}_{\mathsf{IN}} = 1.4 \lor \mathsf{or} \mathsf{V}_{\mathsf{IN}} = \mathsf{V}_{\mathsf{OUT(norm)}} + 0.4 \lor$ (whichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 5   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I } } 0 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O } } { \mathsf { U } } { \mathsf { T } } } = 4 7 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N } } { \mathsf { R } } / { \mathsf { S } } { \mathsf { S } } } = 0$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_17_chart_body_8.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | 1.4 V, RMS Noise \((\mu V/\sqrt{Hz})\) | 1.4 V (VBias=5 V), RMS Noise \((\mu V/\sqrt{Hz})\) | 1.5 V, RMS Noise \((\mu V/\sqrt{Hz})\) | 1.8 V, RMS Noise \((\mu V/\sqrt{Hz})\) | 2.5 V, RMS Noise \((\mu V/\sqrt{Hz})\) | 5.0 V, RMS Noise \((\mu V/\sqrt{Hz})\) |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | ~0.35 | ~0.35 | ~0.35 | ~0.35 | ~0.35 | ~0.35 |
| 100 | ~0.15 | ~0.15 | ~0.15 | ~0.15 | ~0.15 | ~0.15 |
| 1k | ~0.03 | ~0.03 | ~0.03 | ~0.03 | ~0.03 | ~0.03 |
| 10k | ~0.015 | ~0.015 | ~0.015 | ~0.015 | ~0.015 | ~0.015 |
| 100k | ~0.025 | ~0.025 | ~0.025 | ~0.025 | ~0.025 | ~0.025 |
| 1M | ~0.002 | ~0.002 | ~0.002 | ~0.002 | ~0.002 | ~0.002 |
| 10M | ~0.04 | ~0.04 | ~0.04 | ~0.04 | ~0.04 | ~0.04 |
</details>

$$
\begin{array}{r l} & V _ {\text {OUT}} = 0. 7 \mathrm{V}, I _ {\text {OUT}} = 3 \mathrm{A}, C _ {\text {OUT}} = 4 7 \mu \mathrm{F} | | 1 0 \mu \mathrm{F} | | 1 0 \mu \mathrm{F}, C _ {\text {NR / SS}} \\ & \quad = 1 0 \mathrm{nF}, C _ {\text {FF}} = 1 0 \mathrm{nF}, \text {RMS noise BW} = 1 0 \mathrm{Hz to} 1 0 0 \mathrm{kHz} \end{array}
$$

Figure 6-55. Output Noise vs Frequency and $v _ { \mathbb { M } }$

![](images/page_17_chart_body_11.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | Output voltage Noise \((\mu V/\sqrt{Hz})\) :: 10 nF | Output voltage Noise \((\mu V/\sqrt{Hz})\) :: 100 nF |
| --- | --- | --- |
| 10 | ~0.25 | ~0.20 |
| 100 | ~0.08 | ~0.06 |
| 1k | ~0.03 | ~0.03 |
| 10k | ~0.015 | ~0.015 |
| 100k | ~0.015 | ~0.015 |
| 1M | ~0.003 | ~0.003 |
| 10M | ~0.002 | ~0.002 |
</details>

$$
\begin{array}{c} V _ {\text {OUT}} = 0. 7 \mathrm{V}, V _ {\text {IN}} = 1. 1 \mathrm{V}, V _ {\text {BIAS}} = 5 \mathrm{V}, I _ {\text {OUT}} = 3 \mathrm{A}, C _ {\text {OUT}} = \\ 4 7 \mu \mathrm{F} | | 1 0 \mu \mathrm{F} | | 1 0 \mu \mathrm{F}, C _ {\text {FF}} = 1 0 \mathrm{nF}, \text {RMS noise BW} = 1 0 \text {Hz to} \\ 1 0 0 \mathrm{kHz} \end{array}
$$

Figure 6-56. Output Noise vs Frequency and C<sub>NR</sub>/SS

![](images/page_17_chart_body_14.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | 0 nF (µV/RMS) | 0.1 nF (µV/RMS) | 1 nF (µV/RMS) | 10 nF (µV/RMS) | 100 nF (µV/RMS) |
| --- | --- | --- | --- | --- | --- |
| 10 | ~0.3 | ~0.3 | ~0.3 | ~0.3 | ~0.3 |
| 100 | ~0.1 | ~0.1 | ~0.1 | ~0.1 | ~0.1 |
| 1k | ~0.02 | ~0.02 | ~0.03 | ~0.02 | ~0.02 |
| 10k | ~0.02 | ~0.02 | ~0.02 | ~0.02 | ~0.02 |
| 100k | ~0.02 | ~0.02 | ~0.02 | ~0.02 | ~0.02 |
| 1M | ~0.002 | ~0.002 | ~0.002 | ~0.002 | ~0.002 |
| 10M | ~0.005 | ~0.005 | ~0.005 | ~0.005 | ~0.005 |
</details>

$$
\begin{array}{c} V _ {\text {OUT}} = 0. 7 \mathrm{V}, V _ {\text {IN}} = 1. 1 \mathrm{V}, V _ {\text {BIAS}} = 5 \mathrm{V}, I _ {\text {OUT}} = 3 \mathrm{A}, C _ {\text {OUT}} = \\ 4 7 \mu \mathrm{F} | | 1 0 \mu \mathrm{F} | | 1 0 \mu \mathrm{F}, C _ {\text {NR / SS}} = 1 0 \mathrm{nF}, \text {RMS noise BW} = 1 0 \mathrm{Hz} \\ \text {to} 1 0 0 \mathrm{kHz} \end{array}
$$

Figure 6-57. Output Noise vs Frequency and $\mathbf { C } _ { \mathsf { F F } }$

![](images/page_17_chart_body_17.jpg)

<details>
<summary>line</summary>

| Frequency (Hz) | 10 nF, RMS Noise = 17.5 \(\mu VRMS\) \((\mu V/\sqrt{Hz})\) | 100 nF, RMS Noise = 15.8 \(\mu VRMS\) \((\mu V/\sqrt{Hz})\) | 100 nF, (CFF = 100nF), RMS Noise = 11.1 \(\mu VRMS\) \((\mu V/\sqrt{Hz})\) |
| --- | --- | --- | --- |
| 10 | ~2.0 | ~1.5 | ~1.2 |
| 100 | ~0.8 | ~0.6 | ~0.4 |
| 1k | ~0.2 | ~0.3 | ~0.05 |
| 10k | ~0.05 | ~0.06 | ~0.02 |
| 100k | ~0.02 | ~0.02 | ~0.02 |
| 1M | ~0.002 | ~0.002 | ~0.002 |
| 10M | ~0.002 | ~0.002 | ~0.002 |
</details>

$$
\begin{array}{c} V _ {\text {IN}} = V _ {\text {OUT}} + 0. 3 \mathrm{V}, V _ {\text {BIAS}} = 5 \mathrm{V}, I _ {\text {OUT}} = 3 \mathrm{A}, C _ {\text {OUT}} = 4 7 \mu \mathrm{F} \| \\ 1 0 \mu \mathrm{F} \| 1 0 \mu \mathrm{F}, C _ {\text {FF}} = 1 0 \mathrm{nF}, \text {RMS noise BW} = 1 0 \text {Hz to} 1 0 0 \mathrm{kHz} \end{array}
$$

Figure 6-58. Output Noise vs Frequency (5-V Output)

![](images/page_17_chart_body_20.jpg)

<details>
<summary>line</summary>

| Time (ms) | VEN (V) | VOUT CNR/SS = 0 nF (V) | VOUT CNR/SS = 10 nF (V) | VOUT CNR/SS = 47 nF (V) | VOUT CNR/SS = 100 nF (V) |
| --- | --- | --- | --- | --- | --- |
| 0 | ~0.02 | ~0.02 | ~0.02 | ~0.02 | ~0.02 |
| 4 | ~0.02 | ~0.02 | ~0.02 | ~0.02 | ~0.02 |
| 5 | ~1.08 | ~0.72 | ~0.68 | ~0.15 | ~0.05 |
| 6 | ~1.10 | ~0.72 | ~0.70 | ~0.35 | ~0.15 |
| 8 | ~1.10 | ~0.72 | ~0.71 | ~0.65 | ~0.35 |
| 10 | ~1.10 | ~0.72 | ~0.71 | ~0.68 | ~0.48 |
| 12 | ~1.10 | ~0.72 | ~0.71 | ~0.69 | ~0.60 |
| 14 | ~1.10 | ~0.72 | ~0.71 | ~0.69 | ~0.68 |
| 16 | ~1.10 | ~0.72 | ~0.71 | ~0.69 | ~0.69 |
| 18 | ~1.10 | ~0.72 | ~0.71 | ~0.69 | ~0.69 |
| 20 | ~1.10 | ~0.72 | ~0.71 | ~0.69 | ~0.69 |
</details>

$$
\begin{array}{c} V _ {I N} = 1. 2 \mathrm{V}, V _ {O U T} = 0. 7 \mathrm{V}, V _ {B I A S} = 5 \mathrm{V}, I _ {O U T} = 3 \mathrm{A}, \\ C _ {O U T} = 4 7 \mu \mathrm{F} | | 1 0 \mu \mathrm{F} | | 1 0 \mu \mathrm{F}, C _ {F F} = 1 0 \mathrm{nF} \end{array}
$$

Figure 6-59. Start-Up Waveform vs Time and $\mathbf { C _ { N R / S S } }$

![](images/page_17_chart_body_23.jpg)

<details>
<summary>line</summary>

| Time (µs) | IOUT (A) | VOUT = 0.7 V (mV) | VOUT = 0.9 V (mV) | VOUT = 1.1 V (mV) | VOUT = 1.3 V (mV) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | ~0 | ~0 | ~0 | ~0 |
| 20 | 0 | ~0 | ~0 | ~0 | ~0 |
| 40 | 0 | ~-40 | ~-40 | ~-40 | ~-40 |
| 60 | 3 | ~-5 | ~-5 | ~-5 | ~-5 |
| 80 | 3 | ~-2 | ~-2 | ~-2 | ~-2 |
| 100 | 3 | ~-1 | ~-1 | ~-1 | ~-1 |
| 120 | 3 | ~-1 | ~-1 | ~-1 | ~-1 |
| 140 | 3 | ~-1 | ~-1 | ~-1 | ~-1 |
| 160 | 3 | ~-1 | ~-1 | ~-1 | ~-1 |
| 180 | 3 | ~-1 | ~-1 | ~-1 | ~-1 |
| 200 | 3 | ~-1 | ~-1 | ~-1 | ~-1 |
</details>

$$
\begin{array}{c} V _ {I N} = V _ {O U T} + 0. 5 \text {V}, V _ {B I A S} = 5 \text {V}, I _ {O U T} = 1 0 0 \text {mA to 3 A}, \\ \text {slew rate} = 1 \text {A / \mus}, C _ {N R / S S} = C _ {F F} = 1 0 \text {nF}, \\ C _ {O U T} = 4 7 \mu \text {F} | | 1 0 \mu \text {F} | | 1 0 \mu \text {F} \end{array}
$$

Figure 6-60. Load Transient vs Time and $\mathbf { v _ { o u r } }$ With Bias

## 6.9 Typical Characteristics: TPS7A8401A (continued)

at $\mathsf{T}_{\mathsf{A}} = 25^{\circ} \mathsf{C}, \mathsf{V}_{\mathsf{IN}} = 1.4 \lor \mathsf{or} \mathsf{V}_{\mathsf{IN}} = \mathsf{V}_{\mathsf{OUT(norm)}} + 0.4 \lor$ (whichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 5   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I } } 0 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O } } { \mathsf { U } } { \mathsf { T } } } = 4 7 { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N } } { \mathsf { R } } / { \mathsf { S } } { \mathsf { S } } } = 0$ nF, no C<sub>FF</sub>, and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_18_chart_body_8.jpg)

<details>
<summary>line</summary>

| Time (µs) | I_OUT (A) | V_OUT = 0.7 V (mV) | V_OUT = 0.9 V (mV) | V_OUT = 1.1 V (mV) | V_OUT = 1.3 V (mV) |
| --- | --- | --- | --- | --- | --- |
| 0 | ~2.9 | ~0 | ~0 | ~0 | ~0 |
| 40 | ~2.9 | ~0 | ~0 | ~0 | ~0 |
| 50 | ~2.8 | ~25 | ~25 | ~25 | ~25 |
| 60 | 0 | ~5 | ~5 | ~5 | ~5 |
| 80 | 0 | ~3 | ~3 | ~3 | ~3 |
| 100 | 0 | ~2 | ~2 | ~2 | ~2 |
| 120 | 0 | ~2 | ~2 | ~2 | ~2 |
| 140 | 0 | ~2 | ~2 | ~2 | ~2 |
| 160 | 0 | ~2 | ~2 | ~2 | ~2 |
| 180 | 0 | ~2 | ~2 | ~2 | ~2 |
| 200 | 0 | ~2 | ~2 | ~2 | ~2 |
</details>

$$
V _ {I N} = V _ {O U T} + 0. 5 \mathrm{V}, V _ {B I A S} = 5 \mathrm{V}, I _ {O U T} = 3 \mathrm{A} \text {to} 1 0 0 \mathrm{mA},
$$

$$
\text {slew rate} = 1 \mathrm{A} / \mu \mathrm{s}, \mathrm{C} _ {\mathrm{NR/SS}} = \mathrm{C} _ {\mathrm{FF}} = 1 0 \mathrm{nF},
$$

$$
\mathrm{C} _ {\text {OUT}} = 4 7 \mu \mathrm{F} \| 1 0 \mu \mathrm{F} \| 1 0 \mu \mathrm{F}
$$

Figure 6-61. Load Transient vs Time and $\mathbf { v _ { o u r } }$ With Bias

![](images/page_18_chart_body_13.jpg)

<details>
<summary>line</summary>

| Time (µs) | I_OUT (A) | V_OUT (mV) |
| --- | --- | --- |
| 0 | 3 | ~1 |
| 40 | 3 | ~1 |
| 50 | ~2.8 | ~30 |
| 60 | 0 | ~1 |
| 80 | 0 | ~2 |
| 100 | 0 | ~1 |
| 120 | 0 | ~1 |
| 140 | 0 | ~1 |
| 160 | 0 | ~1 |
| 180 | 0 | ~1 |
| 200 | 0 | ~1 |
</details>

$$
V _ {I N} = V _ {O U T} + 0. 5 \mathrm{V}, V _ {O U T} = 0. 7 \mathrm{V}, I _ {O U T} = 3 \mathrm{A} \text {to} 1 0 0 \mathrm{mA},
$$

$$
\begin{array}{r l} \mathrm{C}_{\text{OUT}} & = 47 \mu \mathrm{F} || 10 \mu \mathrm{F} || 10 \mu \mathrm{F}, \\ \mathrm{C}_{\text{NR/SS}} & = \mathrm{C}_{\text{FF}} = 10 \text{nF}, \\ & = 1 \text{A/}\mu \text{s} \end{array}\] slew rate
$$

Figure 6-63. Load Transient vs Time and $\mathbf { v _ { o u r } }$ Without Bias

![](images/page_18_chart_body_17.jpg)

<details>
<summary>line</summary>

| Time \((\mu s)\) | IOUT = 100mA to 3A (mV) | IOUT = 500mA to 3A (mV) | IOUT = 2A to 2.1A (mV) |
| --- | --- | --- | --- |
| 0 | ~0 | ~0 | ~0 |
| 40 | ~-30 | ~-25 | ~0 |
| 60 | ~-4 | ~-4 | ~0 |
| 80 | ~-2 | ~-2 | ~0 |
| 100 | ~-1 | ~-1 | ~0 |
| 105 | ~35 | ~27 | ~1 |
| 120 | ~-8 | ~3 | ~0 |
| 140 | ~1 | ~1 | ~0 |
| 160 | ~1 | ~1 | ~0 |
</details>

$$
\mathrm{V} _ {\mathrm{IN}} = 1. 2 \mathrm{V}, \mathrm{V} _ {\mathrm{OUT}} = 0. 7 \mathrm{V}, \mathrm{V} _ {\mathrm{BIAS}} = 5 \mathrm{V}, \text {slew rate} = 1 \mathrm{A} / \mu \mathrm{s},
$$

$$
\mathrm{C} _ {\text {OUT}} = 4 7 \mu \mathrm{F} | | 1 0 \mu \mathrm{F} | | 1 0 \mu \mathrm{F}, \mathrm{C} _ {\mathrm{NR/SS}} = \mathrm{C} _ {\mathrm{FF}} = 1 0 \mathrm{nF}
$$

Figure 6-65. Load Transient vs Time and DC Load

![](images/page_18_chart_body_21.jpg)

<details>
<summary>line</summary>

| Time \((\mu s)\) | I_OUT (A) | V_OUT (mV) |
| --- | --- | --- |
| 0 | 0 | 0 |
| 45 | 0 | 0 |
| 48 | ~2.5 | ~-35 |
| 60 | 3 | ~-10 |
| 100 | 3.1 | 0 |
| 200 | 3.1 | 0 |
</details>

$$
V _ {I N} = V _ {O U T} + 0. 5 \mathrm{V}, V _ {O U T} = 0. 7 \mathrm{V}, I _ {O U T} = 1 0 0 \mathrm{mA} \text {to} 3 \mathrm{A},
$$

$$
\begin{array}{c} \mathrm{C}_{\text{OUT}} = 47 \mu \mathrm{F} || 10 \mu \mathrm{F} || 10 \mu \mathrm{F}, \\ \mathrm{C}_{\mathrm{NR/SS}} = \mathrm{C}_{\mathrm{FF}} = 10 \mathrm{nF}, \\ \text{slew rate} \\ = 1 \mathrm{A}/\mu \mathrm{s} \end{array}
$$

Figure 6-62. Load Transient vs Time and $\mathbf { v _ { o u r } }$ Without Bias

![](images/page_18_chart_body_25.jpg)

<details>
<summary>line</summary>

| Time (ms) | \(IOUT 0.5 A/\mu sec (\)mV) | \(IOUT 1 A/\mu sec (\)mV) | \(IOUT 2 A/\mu sec (\)mV) |
| --- | --- | --- | --- |
| 0 | ~1 | ~1 | ~1 |
| 0.2 | ~1 | ~1 | -50 |
| 0.4 | ~-6 | ~-6 | ~-6 |
| 0.6 | ~-1 | ~-1 | ~-1 |
| 0.8 | ~0 | ~0 | ~0 |
| 1.0 | ~0 | ~0 | ~0 |
| 1.1 | ~0 | ~28 | ~35 |
| 1.2 | ~20 | ~15 | ~15 |
| 1.4 | ~8 | ~5 | ~5 |
| 1.6 | ~3 | ~2 | ~2 |
| 1.8 | ~2 | ~1 | ~1 |
| 2.0 | ~1 | ~1 | ~1 |
</details>

$$
\mathrm{V} _ {\text {OUT}} = 5 \mathrm{V}, \mathrm{I} _ {\text {OUT,DC}} = 1 0 0 \mathrm{mA}, \mathrm{I} _ {\text {OUT}} = 1 0 0 \mathrm{mA} \text {to} 3 \mathrm{A},
$$

$$
\mathrm{C} _ {\text {OUT}} = 4 7 \mu \mathrm{F} | | 1 0 \mu \mathrm{F} | | 1 0 \mu \mathrm{F}, \mathrm{C} _ {\mathrm{NR/SS}} = \mathrm{C} _ {\mathrm{FF}} = 1 0 \mathrm{nF}
$$

Figure 6-64. Load Transient vs Time and Slew Rate

![](images/page_18_chart_body_29.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(TJ = -55{}^{\circ}C (\)mV) | \(TJ = -40{}^{\circ}C (\)mV) | \(TJ = 0{}^{\circ}C (\)mV) | \(TJ = 25{}^{\circ}C (\)mV) | \(TJ = 85{}^{\circ}C (\)mV) | \(TJ = 125{}^{\circ}C (\)mV) | \(TJ = 150{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.4 | ~110 | ~115 | ~135 | ~145 | ~185 | ~220 | ~265 |
| 1.6 | ~95 | ~100 | ~115 | ~125 | ~160 | ~175 | ~190 |
| 2.0 | ~85 | ~88 | ~100 | ~110 | ~140 | ~155 | ~170 |
| 2.5 | ~85 | ~88 | ~100 | ~110 | ~140 | ~155 | ~165 |
| 3.0 | ~90 | ~92 | ~105 | ~115 | ~145 | ~160 | ~170 |
| 3.5 | ~95 | ~98 | ~110 | ~120 | ~150 | ~165 | ~175 |
| 4.0 | ~100 | ~105 | ~120 | ~130 | ~160 | ~175 | ~185 |
| 4.5 | ~110 | ~115 | ~135 | ~145 | ~175 | ~190 | ~205 |
| 5.0 | ~135 | ~140 | ~165 | ~175 | ~200 | ~220 | ~235 |
| 5.5 | ~220 | ~230 | ~260 | ~270 | ~300 | ~320 | ~340 |
| 6.0 | >480 | >480 | >480 | >480 | >480 | >480 | >480 |
</details>

$$
\mathrm{I} _ {\text {OUT}} = 3 \mathrm{A}
$$

Figure 6-66. Dropout Voltage vs $\mathbf { v _ { \mathbb { N } } }$ Without Bias

## 6.9 Typical Characteristics: TPS7A8401A (continued)

at $\mathrm{T}_{\mathrm{A}}=25^{\circ} \mathrm{C}, \mathrm{V}_{\mathrm{IN}}=1.4 \mathrm{V}$ or $V_{IN} = V_{OUT(norm)} + 0.4V$ (whichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 5   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \mathsf { I O } } \; { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { O U T } } } = 4 7 \; { \mathsf { \mu } } { \mathsf { F } } ,   { \mathsf { C } } _ { { \mathsf { N R } } / { \mathsf { S S } } } = 0$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_19_chart_body_8.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(TJ = -55{}^{\circ}C (\)mV) | \(TJ = -40{}^{\circ}C (\)mV) | \(TJ = 0{}^{\circ}C (\)mV) | \(TJ = 25{}^{\circ}C (\)mV) | \(TJ = 85{}^{\circ}C (\)mV) | \(TJ = 125{}^{\circ}C (\)mV) | \(TJ = 150{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.0 | ~85 | ~95 | ~100 | ~105 | ~125 | ~140 | ~145 |
| 1.5 | ~85 | ~95 | ~100 | ~105 | ~125 | ~140 | ~145 |
| 2.0 | ~85 | ~95 | ~100 | ~105 | ~130 | ~145 | ~150 |
| 2.5 | ~85 | ~95 | ~100 | ~105 | ~130 | ~145 | ~155 |
| 3.0 | ~85 | ~95 | ~100 | ~110 | ~135 | ~150 | ~160 |
| 3.5 | ~90 | ~100 | ~105 | ~115 | ~140 | ~155 | ~165 |
| 4.0 | ~95 | ~105 | ~110 | ~120 | ~145 | ~160 | ~170 |
| 4.5 | ~105 | ~120 | ~130 | ~140 | ~160 | ~175 | ~190 |
| 5.0 | ~130 | ~160 | ~170 | ~180 | ~200 | ~220 | ~235 |
| 5.5 | ~220 | ~240 | ~260 | ~270 | ~290 | ~310 | ~330 |
| 6.0 | ~420 | ~480 | ~520 | ~540 | ~560 | ~580 | ~600 |
</details>

Figure 6-67. Dropout Voltage vs $\mathbf { v } _ { \mathbf { W } }$ With Bias

![](images/page_19_chart_body_10.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(TJ = -55{}^{\circ}C (\)mV) | \(TJ = -40{}^{\circ}C (\)mV) | \(TJ = 0{}^{\circ}C (\)mV) | \(TJ = 25{}^{\circ}C (\)mV) | \(TJ = 85{}^{\circ}C (\)mV) | \(TJ = 125{}^{\circ}C (\)mV) | \(TJ = 150{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.3 | ~10 | ~12 | ~15 | ~18 | ~22 | ~25 | ~28 |
| 0.6 | ~22 | ~25 | ~30 | ~35 | ~42 | ~48 | ~55 |
| 0.9 | ~32 | ~38 | ~45 | ~52 | ~60 | ~68 | ~78 |
| 1.2 | ~42 | ~50 | ~60 | ~70 | ~80 | ~90 | ~105 |
| 1.5 | ~52 | ~62 | ~75 | ~88 | ~100 | ~115 | ~130 |
| 1.8 | ~62 | ~75 | ~90 | ~105 | ~120 | ~140 | ~160 |
| 2.1 | ~72 | ~88 | ~105 | ~120 | ~140 | ~165 | ~190 |
| 2.4 | ~82 | ~100 | ~120 | ~138 | ~160 | ~190 | ~220 |
| 2.7 | ~92 | ~112 | ~135 | ~155 | ~180 | ~215 | ~250 |
| 3.0 | 108 | 115 | 135 | 145 | 185 | 220 | 260 |
</details>

Figure 6-68. Dropout Voltage vs $\mathbf { l _ { o v r } }$ Without Bias

![](images/page_19_chart_body_12.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(TJ = -55{}^{\circ}C (\)mV) | \(TJ = -40{}^{\circ}C (\)mV) | \(TJ = 0{}^{\circ}C (\)mV) | \(TJ = 25{}^{\circ}C (\)mV) | \(TJ = 85{}^{\circ}C (\)mV) | \(TJ = 125{}^{\circ}C (\)mV) | \(TJ = 150{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.3 | ~7 | ~9 | ~11 | ~13 | ~16 | ~18 | ~20 |
| 0.6 | ~15 | ~17 | ~20 | ~24 | ~29 | ~32 | ~35 |
| 0.9 | ~23 | ~26 | ~30 | ~35 | ~41 | ~44 | ~47 |
| 1.2 | ~31 | ~35 | ~40 | ~46 | ~53 | ~56 | ~60 |
| 1.5 | ~39 | ~44 | ~50 | ~57 | ~65 | ~70 | ~74 |
| 1.8 | ~47 | ~53 | ~60 | ~68 | ~77 | ~83 | ~90 |
| 2.1 | ~55 | ~62 | ~70 | ~79 | ~89 | ~96 | ~104 |
| 2.4 | ~63 | ~71 | ~80 | ~90 | ~101 | ~110 | ~119 |
| 2.7 | ~72 | ~80 | ~90 | ~101 | ~113 | ~124 | ~133 |
| 3.0 | ~81 | ~89 | ~100 | ~112 | ~125 | ~138 | ~149 |

VIN = 1.1 V, VBIAS = 5.0 V
</details>

Figure 6-69. Dropout Voltage vs $\mathbf { l o v r }$ With Bias

![](images/page_19_chart_body_14.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(TJ = -55{}^{\circ}C (\)mV) | \(TJ = -40{}^{\circ}C (\)mV) | \(TJ = 0{}^{\circ}C (\)mV) | \(TJ = 25{}^{\circ}C (\)mV) | \(TJ = 85{}^{\circ}C (\)mV) | \(TJ = 125{}^{\circ}C (\)mV) | \(TJ = 150{}^{\circ}C (\)mV) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.3 | ~30 | ~30 | ~30 | ~30 | ~30 | ~30 | ~30 |
| 0.6 | ~60 | ~60 | ~60 | ~60 | ~60 | ~60 | ~60 |
| 0.9 | ~90 | ~90 | ~90 | ~90 | ~90 | ~90 | ~90 |
| 1.2 | ~120 | ~120 | ~120 | ~120 | ~120 | ~120 | ~120 |
| 1.5 | ~150 | ~150 | ~150 | ~150 | ~150 | ~150 | ~150 |
| 1.8 | ~180 | ~180 | ~180 | ~180 | ~180 | ~180 | ~180 |
| 2.1 | ~210 | ~210 | ~210 | ~210 | ~210 | ~210 | ~210 |
| 2.4 | ~240 | ~240 | ~240 | ~240 | ~240 | ~240 | ~240 |
| 2.7 | ~270 | ~270 | ~270 | ~270 | ~270 | ~270 | ~270 |
| 3.0 | ~300 | ~300 | ~300 | ~300 | ~300 | ~300 | ~300 |
</details>

Figure 6-70. Dropout Voltage vs I<sub>OUT</sub> (High $\mathbf { v } _ { \mathsf { M } } )$

![](images/page_19_chart_body_16.jpg)

<details>
<summary>line</summary>

| Output Voltage (V) | \(-40 {}^{\circ}C (%)\) | \(0 {}^{\circ}C (%)\) | \(25 {}^{\circ}C (%)\) | \(85 {}^{\circ}C (%)\) | \(125 {}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- |
| 0.5 | ~-0.025 | ~-0.015 | ~-0.005 | ~0.000 | ~0.045 |
| 1.0 | ~-0.025 | ~-0.018 | ~-0.010 | ~-0.005 | ~0.030 |
| 1.5 | ~-0.025 | ~-0.020 | ~-0.015 | ~-0.010 | ~0.015 |
| 2.0 | ~-0.025 | ~-0.022 | ~-0.020 | ~-0.015 | ~0.005 |
| 2.5 | ~-0.025 | ~-0.025 | ~-0.025 | ~-0.020 | ~-0.010 |
| 3.0 | ~-0.025 | ~-0.028 | ~-0.030 | ~-0.025 | ~-0.025 |
| 3.3 | ~-0.025 | ~-0.028 | ~-0.030 | ~-0.030 | ~-0.030 |
| 3.5 | ~-0.025 | ~-0.025 | ~-0.025 | ~-0.025 | ~-0.025 |
| 4.0 | ~-0.015 | ~-0.015 | ~-0.015 | ~-0.015 | ~-0.015 |
| 4.5 | ~-0.010 | ~-0.010 | ~-0.010 | ~-0.010 | ~-0.010 |
| 5.2 | ~-0.015 | ~-0.015 | ~-0.015 | ~-0.015 | ~-0.015 |
</details>

Figure 6-71. Load Regulation vs $\mathbf { v _ { o u r } }$

![](images/page_19_chart_body_18.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-55{}^{\circ}C (%)\) | \(-40{}^{\circ}C (%)\) | \(0{}^{\circ}C (%)\) | \(25{}^{\circ}C (%)\) | \(85{}^{\circ}C (%)\) | \(125{}^{\circ}C (%)\) | \(150{}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.6 | ~0.005 | ~-0.005 | ~0.005 | ~0.02 | ~0.025 | ~0.055 | ~0.105 |
| 1.2 | ~-0.005 | ~-0.015 | ~0.005 | ~0.03 | ~0.03 | ~0.08 | ~0.155 |
| 1.8 | ~-0.015 | ~-0.025 | ~0.005 | ~0.03 | ~0.035 | ~0.105 | ~0.205 |
| 2.4 | ~-0.025 | ~-0.035 | ~0.005 | ~0.03 | ~0.04 | ~0.13 | ~0.25 |
| 3 | ~-0.035 | ~-0.045 | ~0.005 | ~0.025 | ~0.045 | ~0.15 | ~0.305 |
</details>

Figure 6-72. Load Regulation vs I<sub>OUT</sub>

## 6.9 Typical Characteristics: TPS7A8401A (continued)

at $\mathsf{T}_{\mathsf{A}} = 25^{\circ} \mathsf{C}, \mathsf{V}_{\mathsf{IN}} = 1.4 \lor \mathsf{or} \mathsf{V}_{\mathsf{IN}} = \mathsf{V}_{\mathsf{OUT(norm)}} + 0.4 \lor$ (whichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 5   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \sf I O } \; { \sf \mu F } ,   { \sf C } _ { \sf O U T } = 4 7 \; { \sf \mu F } ,   { \sf C } _ { \sf N R / S S } = 0$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_20_chart_body_8.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-55{}^{\circ}C\) (%) | \(-40{}^{\circ}C (%)\) | \(0{}^{\circ}C (%)\) | \(25{}^{\circ}C (%)\) | \(125{}^{\circ}C (%)\) | \(150{}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | ~-0.001 | ~-0.001 | ~-0.001 | ~-0.001 | ~-0.001 | ~-0.001 |
| 0.6 | ~-0.003 | ~-0.003 | ~-0.003 | ~-0.003 | ~-0.003 | ~-0.003 |
| 1.2 | ~-0.007 | ~-0.007 | ~-0.007 | ~-0.007 | ~-0.007 | ~-0.008 |
| 1.8 | ~-0.012 | ~-0.012 | ~-0.012 | ~-0.012 | ~-0.012 | ~-0.014 |
| 2.4 | ~-0.017 | ~-0.017 | ~-0.017 | ~-0.017 | ~-0.017 | ~-0.022 |
| 3 | ~-0.022 | ~-0.022 | ~-0.022 | ~-0.022 | ~-0.022 | ~-0.031 |
</details>

Figure 6-73. Load Regulation vs $\mathbf { l _ { o v r } }$ (3.3-V Output)

![](images/page_20_chart_body_10.jpg)

<details>
<summary>line</summary>

| Output Current (A) | \(-55{}^{\circ}C\) | \(-40{}^{\circ}C\) | \(0{}^{\circ}C\) | \(25{}^{\circ}C\) | \(85{}^{\circ}C\) | \(125{}^{\circ}C\) | \(150{}^{\circ}C\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.6 | ~-0.001 | ~-0.002 | ~-0.003 | ~-0.004 | ~-0.001 | ~0.001 | ~0.003 |
| 1.2 | ~-0.004 | ~-0.005 | ~-0.006 | ~-0.007 | ~-0.002 | ~0.003 | ~0.005 |
| 1.8 | ~-0.007 | ~-0.008 | ~-0.009 | ~-0.010 | ~-0.001 | ~0.008 | ~0.011 |
| 2.4 | ~-0.006 | ~-0.005 | ~-0.004 | ~-0.003 | ~0.008 | ~0.021 | ~0.024 |
| 3 | 0 | 0 | 0.011 | 0.011 | 0.033 | 0.059 | 0.072 |
</details>

Figure 6-74. Load Regulation vs $\mathbf { l _ { o v r } }$ (5-V Output)

![](images/page_20_chart_body_12.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-55{}^{\circ}C\) | \(-40{}^{\circ}C\) | \(0{}^{\circ}C\) | \(25{}^{\circ}C\) | \(85{}^{\circ}C\) | \(125{}^{\circ}C\) | \(150{}^{\circ}C\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.5 | ~-0.005 | ~-0.005 | ~-0.005 | ~-0.005 | ~-0.06 | ~-0.14 | ~-0.24 |
| 3.0 | ~-0.02 | ~-0.02 | ~-0.02 | ~-0.02 | ~-0.08 | ~-0.16 | ~-0.27 |
| 6.5 | ~-0.03 | ~-0.03 | ~-0.03 | ~-0.03 | ~-0.09 | ~-0.17 | ~-0.27 |
</details>

Figure 6-75. Line Regulation vs $\mathbf { v } _ { \mathbb { M } }$

![](images/page_20_chart_body_14.jpg)

<details>
<summary>line</summary>

| Bias Voltage (V) | \(TJ = -55{}^{\circ}C (\)ppm) | \(TJ = -40{}^{\circ}C (\)ppm) | \(TJ = 0{}^{\circ}C (\)ppm) | \(TJ = 25{}^{\circ}C (\)ppm) | \(TJ = 85{}^{\circ}C (\)ppm) | \(TJ = 125{}^{\circ}C (\)ppm) | \(TJ = 150{}^{\circ}C (\)ppm) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3.5 | ~-8 | ~-9 | ~-10 | ~-12 | ~-15 | ~-18 | ~-25 |
| 4.0 | ~-15 | ~-16 | ~-17 | ~-20 | ~-25 | ~-30 | ~-50 |
| 4.5 | ~-22 | ~-23 | ~-24 | ~-28 | ~-35 | ~-42 | ~-75 |
| 5.0 | ~-28 | ~-29 | ~-30 | ~-35 | ~-42 | ~-55 | ~-95 |
| 5.5 | ~-35 | ~-36 | ~-37 | ~-42 | ~-50 | ~-68 | ~-110 |
| 6.0 | ~-42 | ~-43 | ~-44 | ~-50 | ~-58 | ~-80 | ~-125 |
| 6.5 | ~-58 | ~-56 | ~-54 | ~-64 | ~-68 | ~-95 | ~-148 |
</details>

Figure 6-76. Line Regulation With Bias

![](images/page_20_chart_body_16.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(TJ = -55{}^{\circ}C (%)\) | \(TJ = -40{}^{\circ}C (%)\) | \(TJ = 0{}^{\circ}C (%)\) | \(TJ = 25{}^{\circ}C (%)\) | \(TJ = 85{}^{\circ}C (%)\) | \(TJ = 125{}^{\circ}C (%)\) | \(TJ = 150{}^{\circ}C (%)\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 5.6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5.65 | ~-14 | ~-16 | ~-13 | ~-11 | ~-10 | ~-7 | ~4 |
| 5.75 | ~-14 | ~-20 | ~-19 | ~-16 | ~-15 | ~-12 | ~-3 |
| 6.0 | ~-21 | ~-22 | ~-23 | ~-24 | ~-19 | ~-19 | ~-13 |
| 6.25 | ~-28 | ~-29 | ~-30 | ~-30 | ~-28 | ~-28 | ~-24 |
| 6.5 | ~-34 | ~-35 | ~-36 | ~-36 | ~-34 | ~-38 | ~-34 |
</details>

Figure 6-77. Line Regulation vs $\mathbf { v } _ { \mathbb { M } }$ (5.15-V Output)

![](images/page_20_chart_body_18.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-55{}^{\circ}C (\)mA) | \(-40{}^{\circ}C (\)mA) | \(0{}^{\circ}C (\)mA) | \(25{}^{\circ}C (\)mA) | \(85{}^{\circ}C (\)mA) | \(125{}^{\circ}C (\)mA) | \(150{}^{\circ}C (\)mA) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.5 | ~2.15 | ~2.25 | ~2.55 | ~2.70 | ~3.00 | ~3.00 | ~2.85 |
| 2.5 | ~2.35 | ~2.48 | ~2.80 | ~3.00 | ~3.38 | ~3.55 | ~3.60 |
| 3.5 | ~2.38 | ~2.50 | ~2.82 | ~3.02 | ~3.42 | ~3.60 | ~3.68 |
| 4.5 | ~2.40 | ~2.51 | ~2.84 | ~3.04 | ~3.44 | ~3.62 | ~3.70 |
| 5.5 | ~2.41 | ~2.52 | ~2.86 | ~3.06 | ~3.46 | ~3.64 | ~3.72 |
| 6.5 | ~2.42 | ~2.53 | ~2.88 | ~3.08 | ~3.48 | ~3.66 | ~3.74 |
</details>

Figure 6-78. Ground Pin Current vs $\mathbf { v } _ { \mathbf { W } }$

## 6.9 Typical Characteristics: TPS7A8401A (continued)

at $\mathrm{T}_{\mathrm{A}}=25^{\circ} \mathrm{C}, \mathrm{V}_{\mathrm{IN}}=1.4 \mathrm{V}$ or $V_{IN} = V_{OUT(norm)} + 0.4V$ (whichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 5   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \sf I O } \; { \sf \mu F } ,   { \sf C } _ { \sf O U T } = 4 7 \; { \sf \mu F } ,   { \sf C } _ { \sf N R / S S } = 0$ nF, no $\mathsf { C } _ { \mathsf { F F } } ,$ and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_21_chart_body_8.jpg)

<details>
<summary>line</summary>

| Bias Voltage (V) | \(-55{}^{\circ}C (\)mA) | \(-40{}^{\circ}C (\)mA) | \(0{}^{\circ}C (\)mA) | \(25{}^{\circ}C (\)mA) | \(85{}^{\circ}C (\)mA) | \(125{}^{\circ}C (\)mA) | \(150{}^{\circ}C (\)mA) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.0 | ~1.6 | ~1.75 | ~2.05 | ~2.25 | ~2.55 | ~2.7 | ~2.8 |
| 3.5 | ~1.6 | ~1.75 | ~2.05 | ~2.25 | ~2.55 | ~2.7 | ~2.8 |
| 4.0 | ~1.6 | ~1.75 | ~2.05 | ~2.25 | ~2.55 | ~2.7 | ~2.8 |
| 4.5 | ~1.6 | ~1.75 | ~2.05 | ~2.25 | ~2.55 | ~2.7 | ~2.8 |
| 5.0 | ~1.6 | ~1.75 | ~2.05 | ~2.25 | ~2.55 | ~2.7 | ~2.8 |
| 5.5 | ~1.6 | ~1.75 | ~2.05 | ~2.25 | ~2.55 | ~2.7 | ~2.8 |
| 6.0 | ~1.6 | ~1.75 | ~2.05 | ~2.25 | ~2.55 | ~2.7 | ~2.8 |
| 6.5 | ~1.6 | ~1.75 | ~2.05 | ~2.25 | ~2.55 | ~2.7 | ~2.8 |
</details>

Figure 6-79. Bias Pin Current With Bias

![](images/page_21_chart_body_10.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-55{}^{\circ}C (\mu A)\) | \(-40{}^{\circ}C (\mu A)\) | \(0{}^{\circ}C (\mu A)\) | \(25{}^{\circ}C (\mu A)\) | \(85{}^{\circ}C (\mu A)\) | \(125{}^{\circ}C (\mu A)\) | \(150{}^{\circ}C (\mu A)\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.0 | ~0.1 | ~0.2 | ~0.3 | ~0.4 | ~0.7 | ~1.6 | ~3.3 |
| 1.5 | ~0.2 | ~0.3 | ~0.5 | ~0.6 | ~1.0 | ~2.0 | ~3.8 |
| 2.0 | ~0.3 | ~0.4 | ~0.7 | ~0.8 | ~1.3 | ~2.4 | ~4.3 |
| 2.5 | ~0.4 | ~0.5 | ~0.9 | ~1.0 | ~1.6 | ~2.7 | ~4.8 |
| 3.0 | ~0.5 | ~0.6 | ~1.1 | ~1.2 | ~1.9 | ~3.0 | ~5.3 |
| 3.5 | ~0.6 | ~0.7 | ~1.3 | ~1.4 | ~2.1 | ~3.3 | ~5.8 |
| 4.0 | ~0.7 | ~0.8 | ~1.5 | ~1.6 | ~2.3 | ~3.6 | ~6.3 |
| 4.5 | ~0.8 | ~0.9 | ~1.7 | ~1.8 | ~2.5 | ~3.9 | ~6.8 |
| 5.0 | ~0.9 | ~1.0 | ~1.9 | ~2.0 | ~2.7 | ~4.2 | ~7.3 |
| 5.5 | ~1.0 | ~1.1 | ~2.1 | ~2.2 | ~2.9 | ~4.5 | ~7.8 |
| 6.0 | ~1.1 | ~1.2 | ~2.3 | ~2.4 | ~3.1 | ~4.8 | ~8.3 |
| 6.5 | ~1.2 | ~1.3 | ~2.5 | ~2.6 | ~3.3 | ~5.1 | ~8.9 |

VBIAS = 0 V
</details>

Figure 6-80. Shutdown Current vs $\mathbf { v } _ { \mathbb { M } }$

![](images/page_21_chart_body_12.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-55{}^{\circ}C\) (µA) | \(-40{}^{\circ}C\) (µA) | \(0{}^{\circ}C\) (µA) | \(25{}^{\circ}C\) (µA) | \(85{}^{\circ}C\) (µA) | \(125{}^{\circ}C\) (µA) | \(150{}^{\circ}C\) (µA) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.0 | ~0.45 | ~0.45 | ~0.45 | ~0.45 | ~0.6 | ~1.5 | ~3.5 |
| 3.5 | ~0.55 | ~0.55 | ~0.6 | ~0.6 | ~0.9 | ~1.8 | ~3.9 |
| 4.0 | ~0.65 | ~0.65 | ~0.75 | ~0.8 | ~1.25 | ~2.2 | ~4.3 |
| 4.5 | ~0.75 | ~0.75 | ~0.9 | ~1.0 | ~1.45 | ~2.45 | ~4.6 |
| 5.0 | ~0.85 | ~0.85 | ~1.05 | ~1.15 | ~1.65 | ~2.7 | ~4.9 |
| 5.5 | ~0.95 | ~0.95 | ~1.2 | ~1.3 | ~1.8 | ~2.9 | ~5.1 |
| 6.0 | ~1.05 | ~1.05 | ~1.35 | ~1.45 | ~1.95 | ~3.1 | ~5.3 |
| 6.5 | ~1.15 | ~1.15 | ~1.45 | ~1.6 | ~2.05 | ~3.25 | ~5.5 |
</details>

Figure 6-81. Shutdown Current vs $\mathbf { v } _ { \mathbb { M } }$ With Bias

![](images/page_21_chart_body_14.jpg)

<details>
<summary>line</summary>

| Input Voltage (V) | \(-55{}^{\circ}C (\mu A)\) | \(-40{}^{\circ}C (\mu A)\) | \(0{}^{\circ}C (\mu A)\) | \(25{}^{\circ}C (\mu A)\) | \(85{}^{\circ}C (\mu A)\) | \(125{}^{\circ}C (\mu A)\) | \(150{}^{\circ}C (\mu A)\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1.5 | ~5.2 | ~5.3 | ~5.5 | ~5.7 | ~6.3 | ~6.8 | ~7.1 |
| 2.0 | ~5.3 | ~5.4 | ~5.6 | ~5.8 | ~6.4 | ~6.9 | ~7.2 |
| 2.5 | ~5.4 | ~5.5 | ~5.7 | ~5.9 | ~6.5 | ~7.0 | ~7.3 |
| 3.0 | ~5.5 | ~5.6 | ~5.8 | ~6.0 | ~6.6 | ~7.1 | ~7.4 |
| 3.5 | ~5.6 | ~5.7 | ~5.9 | ~6.1 | ~6.7 | ~7.2 | ~7.5 |
| 4.0 | ~5.7 | ~5.8 | ~6.0 | ~6.2 | ~6.8 | ~7.3 | ~7.6 |
| 4.5 | ~5.8 | ~5.9 | ~6.1 | ~6.3 | ~6.9 | ~7.4 | ~7.7 |
| 5.0 | ~5.9 | ~6.0 | ~6.2 | ~6.4 | ~7.0 | ~7.5 | ~7.8 |
| 5.5 | ~6.0 | ~6.1 | ~6.3 | ~6.5 | ~7.1 | ~7.6 | ~7.9 |
| 6.0 | ~6.1 | ~6.2 | ~6.4 | ~6.6 | ~7.2 | ~7.7 | ~8.0 |
| 6.5 | ~6.2 | ~6.3 | ~6.5 | ~6.7 | ~7.3 | ~7.8 | ~8.1 |
</details>

Figure 6-82. I<sub>NR</sub>/SS Current vs $\mathbf { v } _ { \mathbb { M } }$

![](images/page_21_chart_body_16.jpg)

<details>
<summary>line</summary>

| Temperature \(({}^{\circ}C)\) | VUVLO2 w/o BIAS (V) | VUVLO2 w/o BIAS (V) | VUVLO1w/ BIAS (V) | VUVLO1w/ BIAS (V) |
| --- | --- | --- | --- | --- |
| -60 | ~1.09 | ~1.26 | ~0.80 | ~1.05 |
| 0 | ~1.08 | ~1.30 | ~0.74 | ~1.03 |
| 30 | ~1.07 | ~1.31 | ~0.71 | ~1.01 |
| 60 | ~1.06 | ~1.32 | ~0.69 | ~1.00 |
| 90 | ~1.04 | ~1.33 | ~0.67 | ~0.98 |
| 120 | ~1.02 | ~1.34 | ~0.65 | ~0.96 |
| 150 | ~1.00 | ~1.35 | ~0.63 | ~0.94 |
</details>

Figure 6-83. $\mathbf { v } _ { \mathbb { M } }$ UVLO vs Temperature

![](images/page_21_chart_body_18.jpg)

<details>
<summary>line</summary>

| Temperature \(({}^{\circ}C)\) | V_UVLO(BIAS) (V_IN rising) | V_UVLO(BIAS) (V_IN falling) |
| --- | --- | --- |
| -60 | ~2.53 | ~2.81 |
| 0 | ~2.54 | ~2.82 |
| 30 | ~2.55 | ~2.83 |
| 60 | ~2.56 | ~2.84 |
| 90 | ~2.57 | ~2.85 |
| 120 | ~2.57 | ~2.85 |
| 150 | ~2.56 | ~2.84 |
</details>

Figure 6-84. $\mathbf { v _ { B l A s } }$ UVLO vs Temperature

## 6.9 Typical Characteristics: TPS7A8401A (continued)

at $\mathsf{T}_{\mathsf{A}} = 25^{\circ}\mathsf{C}, \mathsf{V}_{\mathsf{IN}} = 1.4\mathsf{V}\mathsf{or}\mathsf{V}_{\mathsf{IN}} = \mathsf{V}_{\mathsf{OUT}(\mathsf{norm})} + 0.4\mathsf{V}$ (whichever is greater), $\mathsf { V _ { B I A S } = o p e n ,   V _ { O U T ( n o m ) } = 0 . 5   V ,   V _ { E N } = 1 . 1   V ,   C _ { I N } }$ = ${ \sf I O } ~ { \sf \mu F } ,   { \sf C } _ { \sf O U T } = 4 7 ~ { \sf \mu F } ,   { \sf C } _ { \sf N R / S S } = 0$ nF, no C<sub>FF</sub>, and PG pin pulled up to $\nabla _ { \mathbb { N } }$ with 100 kΩ (unless otherwise noted)

![](images/page_22_chart_body_8.jpg)

<details>
<summary>line</summary>

| Temperature \(({}^{\circ}C)\) | VIH(EN) VIN = 1.4V (V) | VIH(EN) VIN = 6.5V (V) | VIL(EN) VIN = 1.4V (V) | VIL(EN) VIN = 6.5V (V) |
| --- | --- | --- | --- | --- |
| -60 | ~0.85 | ~0.85 | ~0.85 | ~0.75 |
| 150 | ~0.74 | ~0.75 | ~0.59 | ~0.59 |
</details>

Figure 6-85. Enable Threshold vs Temperature

![](images/page_22_chart_body_10.jpg)

<details>
<summary>line</summary>

| PG Sink Current (mA) | \(-55{}^{\circ}C (V)\) | \(-40{}^{\circ}C (V)\) | \(0{}^{\circ}C (V)\) | \(25{}^{\circ}C (V)\) | \(85{}^{\circ}C (V)\) | \(125{}^{\circ}C (V)\) | \(150{}^{\circ}C (V)\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.25 | ~0.035 | ~0.038 | ~0.042 | ~0.045 | ~0.048 | ~0.052 | ~0.055 |
| 0.5 | ~0.075 | ~0.082 | ~0.092 | ~0.102 | ~0.112 | ~0.122 | ~0.132 |
| 0.75 | ~0.115 | ~0.125 | ~0.138 | ~0.152 | ~0.168 | ~0.182 | ~0.198 |
| 1 | ~0.162 | ~0.172 | ~0.188 | ~0.205 | ~0.222 | ~0.238 | ~0.255 |
| 1.25 | ~0.212 | ~0.222 | ~0.238 | ~0.258 | ~0.278 | ~0.298 | ~0.318 |
| 1.5 | ~0.262 | ~0.272 | ~0.292 | ~0.315 | ~0.338 | ~0.362 | ~0.385 |
| 1.75 | ~0.312 | ~0.322 | ~0.345 | ~0.368 | ~0.392 | ~0.418 | ~0.445 |
| 2 | ~0.362 | ~0.382 | ~0.415 | ~0.448 | ~0.478 | ~0.508 | ~0.542 |
</details>

Figure 6-86. PG Voltage vs PG Current Sink

![](images/page_22_chart_body_12.jpg)

<details>
<summary>line</summary>

| PG Sink Current (mA) | \(TJ = -55{}^{\circ}C (V)\) | \(TJ = -40{}^{\circ}C (V)\) | \(TJ = 0{}^{\circ}C (V)\) | \(TJ = 25{}^{\circ}C (V)\) | \(TJ = 85{}^{\circ}C (V)\) | \(TJ = 125{}^{\circ}C (V)\) | \(TJ = 150{}^{\circ}C (V)\) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0.25 | ~0.03 | ~0.03 | ~0.03 | ~0.03 | ~0.03 | ~0.03 | ~0.03 |
| 0.5 | ~0.06 | ~0.06 | ~0.06 | ~0.06 | ~0.06 | ~0.06 | ~0.06 |
| 0.75 | ~0.09 | ~0.09 | ~0.09 | ~0.09 | ~0.09 | ~0.09 | ~0.09 |
| 1.0 | ~0.12 | ~0.12 | ~0.12 | ~0.12 | ~0.12 | ~0.12 | ~0.12 |
| 1.25 | ~0.15 | ~0.15 | ~0.15 | ~0.15 | ~0.15 | ~0.15 | ~0.15 |
| 1.5 | ~0.18 | ~0.18 | ~0.18 | ~0.18 | ~0.18 | ~0.18 | ~0.18 |
| 1.75 | ~0.21 | ~0.21 | ~0.21 | ~0.21 | ~0.21 | ~0.21 | ~0.21 |
| 2.0 | ~0.24 | ~0.24 | ~0.24 | ~0.24 | ~0.24 | ~0.24 | ~0.24 |
</details>

Figure 6-87. PG Voltage vs PG Current Sink

![](images/page_22_chart_body_14.jpg)

<details>
<summary>line</summary>

| Temperature \(({}^{\circ}C)\) | VIT(PG)+ Rising, VIN = 1.4 V | VIT(PG)+ Rising, VIN = 6.5 V | VIT(PG)+ Falling, VIN = 1.4 V | VIT(PG)+ Falling, VIN = 6.5 V |
| --- | --- | --- | --- | --- |
| -40 | — | ~90.2 | — | ~85.1 |
| 125 | — | ~90.6 | — | ~85.5 |
</details>

Figure 6-88. PG Threshold vs Temperature

## 7 Detailed Description

## 7.1 Overview

The TPS7A84A is a high-current (3 A), low-noise (4.4 $\mathsf { \mu V _ { R M S } ) }$ , high accuracy (0.75%) low-dropout linear voltage regulator (LDO). These features make the device a robust solution to solve many challenging problems in generating a clean, accurate power supply.

The TPS7A84A has several features that makes the device useful in a variety of applications. See Table 7-1 for a categorization of the functionalities shown in the Functional Block Diagrams section.

Overall, these features make the TPS7A84 the component of choice due to its versatility and ability to generate a supply for most applications.

Table 7-1. Features

<table><tr><td>VOLTAGE REGULATION</td><td>SYSTEM START-UP</td><td>INTERNAL PROTECTION</td></tr><tr><td>High accuracy</td><td>Programmable soft-start</td><td>Foldback current limit</td></tr><tr><td>Low-noise, high-PSRR output</td><td>No sequencing requirement between BIAS, IN and EN</td><td rowspan="3">Thermal shutdown</td></tr><tr><td rowspan="2">Fast transient response</td><td>Power-good output</td></tr><tr><td>Start-up with negative bias on OUT</td></tr></table>

## 7.2 Functional Block Diagrams

![](images/page_23_image_body_14.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  IN["IN"] --> PSRR["PSRR Boost"]
  BIAS["BIAS"] --> ChargePump["Charge Pump"]
  NR/SS["NR/SS"] --> VREF["0.8-V VREF"]
  EN["EN"] --> InternalController["Internal Controller"]
  ThermalShutdown["Thermal Shutdown"] --> VREF
  InternalController --> UVLO_Circuits["UVLO Circuits"]
  ExternalCircuit["External Circuit"] --> VoltageScale["0.88 x VREF"]
  ExternalCircuit --> ErrorAmp["Error Amp"]
  ExternalCircuit --> ActiveDischarge["Active Discharge"]
  VoltageScale --> R1["R1 = 2xR = 12.1 kΩ"]
  R1 --> SNS["SNS"]
  R1 --> FB["FB"]
  R1 --> ANYOUTNetwork["ANY-OUT Network"]
  PG["PG"] --> ANYOUTNetwork
  ANYOUTNetwork --> PG
  %% Connections from main circuit to specific components like Power Supply (PSRR) and Control Loop (Current Limit)
  %% Connections between components like VREF and ErrorAmp
  %% Connections between components like Current Limit and ActiveDischarge
  %% Connections between components like Voltage Scale and Control Loop
  %% Connections between components like ANOVA and Power Supply
  %% Connections between components like ANOVA and Control Loop
  %% Connections between components including Power Supply (1.6V, 800mV, etc.)
  %% Connections between components including Power Supply (400mV, etc.)
  %% Connections between components including Power Supply (200mV, etc.)
  %% Connections between components including Power Supply (100mV, etc.)
  %% Connections between components including Power Supply (50mV, etc.)
  %% Connections between components including Power Supply (32xR = 193.6kΩ, etc.)
  %% Connections between components including Power Supply (8xR = 48.4kΩ, etc.)
  %% Connections between components including Power Supply (4xR = 24.2kΩ, etc.)
  %% Connections between components including Power Supply (2xR = 12.1kΩ, etc.)
  %% Connections between components including Power Supply (1xR = 6.05kΩ, etc.)
  %% Connections between components including Power Supply (16xR = 96.8kΩ, etc.)
  %% Connections between components including Power Supply (32xR = 193.6kΩ, etc.)
  %% Connections between components including Power Supply (8xR = 48.4kΩ, etc.)
  %% Connections between components including Power Supply (4xR = 24.2kΩ, etc.)
  %% Connections between components including Power Supply (2xR = 12.1kΩ, etc.)
  %% connections involving ErrorAmp and ActiveDischarge
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAmp
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAMP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWP
  %% Connections between components including ErrorAWWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWLPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPs
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
  %% Connections between components including ErrorAWWPp
```
</details>

For the ANY-OUT network, the ratios between the values are highly accurate as a result of matching, but the actual resistance may vary significantly from the numbers listed.

Figure 7-1. TPS7A8400A Block Diagram

![](images/page_24_image_body_6.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  IN["IN"] --> PSRR["PSRR Boost"]
  BIAS["BIAS"] --> ChargePump["Charge Pump"]
  NR/SS["NR/SS"] --> VREF["0.5-V VREF"]
  EN["EN"] --> InternalController["Internal Controller"]
  ThermalShutdown["Thermal Shutdown"] --> VREF
  InternalController --> UVLO_Circuits["UVLO Circuits"]
  ExternalCircuit["External Circuit"] --> VoltageREF["0.88 x VREF"]
  ExternalCircuit --> ErrorAmp["+ Error Amp"]
  ExternalCircuit --> ActiveDischarge["Active Discharge"]
  VoltageREF --> ErrorAmp
  VoltageREF --> ActiveDischarge
  CurrentLimit["Current Limit"] --> ActiveDischarge
  RNR/SS["RNR/SS = 250 kΩ"] --> VREF
  INR/SS["INR/SS"] --> VREF
  R1["R1 = 1.6xR = 9.6 kΩ"] --> SNS
  R1 --> FB
  FB --> ANYOUTNetwork["ANY-OUT Network"]
  ANYOUTNetwork --> PG["PG"]
  PG --> OUT["OUT"]
```
</details>

For the ANY-OUT network, the ratios between the values are highly accurate as a result of matching, but the actual resistance may vary significantly from the numbers listed.

Figure 7-2. TPS7A8401A Block Diagram

## 7.3 Feature Description

## 7.3.1 Voltage Regulation Features

## 7.3.1.1 DC Regulation

An LDO functions as a class-B amplifier in which the input signal is the internal reference voltage $( \mathsf { V } _ { \mathsf { R E F } } )$ , as shown in Figure 7-3. V<sub>REF</sub> is designed to have a very low bandwidth at the input to the error amplifier through the use of a low-pass filter $( V _ { \mathsf { N R / S S } } )$

As such, the reference can be considered as a pure dc input signal. The low output impedance of an LDO comes from the combination of the output capacitor and pass element. The pass element also presents a high input impedance to the source voltage when operating as a current source. A positive LDO can only source current because of the class-B architecture.

This device achieves a maximum of 0.75% output voltage accuracy primarily because of the high-precision band-gap voltage $( \mathsf { V _ { B G } } )$ that creates $V _ { \mathsf { R E F } }$ . The low dropout voltage $( \mathsf { V } _ { \mathsf { D O } } )$ reduces the thermal power dissipation required by the device to regulate the output voltage at a given current level, thereby improving system efficiency. These features combine to make this device a good approximation of an ideal voltage source.

![](images/page_25_image_body_12.jpg)

<details>
<summary>text_image</summary>

VIN
VREF
+
-
I
To Load
R1
R2
GND
</details>

$$
V _ {\text {OUT}} = V _ {\text {REF}} \times (1 + R _ {1} / R _ {2}).
$$

Figure 7-3. Simplified Regulation Circuit

## 7.3.1.2 AC and Transient Response

The LDO responds quickly to a transient (large-signal response) on the input supply (line transient) or the output current (load transient) resulting from the LDO high-input impedance and low output-impedance across frequency. This same capability also means that the LDO has a high power-supply rejection ratio (PSRR) and, when coupled with a low internal noise-floor $( \nabla _ { \mathsf { n } } )$ , the LDO approximates an ideal power supply in ac (smallsignal) and large-signal conditions.

The choice of external component values optimizes the small- and large-signal response. The NR/SS capacitor $( C _ { \mathsf { N R / S S } } )$ and feed-forward capacitor $( \mathsf { C } _ { \mathsf { F F } } )$ easily reduce the device noise floor and improve PSRR; see the Optimizing Noise and PSRR section for more information on optimizing the noise and PSRR performance.

## 7.3.2 System Start-Up Features

In many different applications, the power-supply output must turn on within a specific window of time to either ensure proper operation of the load or to minimize the loading on the input supply or other sequencing requirements. The LDO start-up is well-controlled and user-adjustable, solving the demanding requirements faced by many power-supply design engineers in a simple fashion.

## 7.3.2.1 Programmable Soft Start (NR/SS)

Soft start directly controls the output start-up time and indirectly controls the output current during start-up (inrush current).

The external capacitor at the NR/SS pin $( C _ { \mathsf { N R / S S } } )$ sets the output start-up time by setting the rise time of the internal reference $( V _ { \mathsf { N R / S S } } )$ , as illustrated in Figure 7-4.

![](images/page_26_image_body_4.jpg)

<details>
<summary>text_image</summary>

SW
INR/SS
RNR
VREF
CNR/SS
GND
VFB
</details>

Figure 7-4. Simplified Soft-Start Circuit

## 7.3.2.2 Internal Sequencing

Controlling when a single power supply turns on can be difficult in a power distribution network (PDN) because of the high power levels inherent in a PDN, and the variations between all of the supplies. The LDO turnon and turnoff time is set by the enable circuit (EN) and undervoltage lockout circuits $( \mathsf { U V L O } _ { 1 , 2 ( \mathsf { I N } ) }$ and $\mathsf { U V L O _ { B | A S } ) }$ , as shown in Figure 7-5 and Table 7-2.

![](images/page_26_image_body_8.jpg)

Figure 7-5. Simplified Turnon Control

Table 7-2. Internal Sequencing Functionality Table

<table><tr><td>INPUT VOLTAGE</td><td>BIAS VOLTAGE</td><td>ENABLE STATUS</td><td>LDO STATUS</td><td>ACTIVE DISCHARGE</td><td>POWER GOOD</td></tr><tr><td rowspan="3"> $V_{IN} \geq V_{UVLO\_1,2(IN)}$ </td><td rowspan="2"> $V_{BIAS} \geq V_{UVLO(BIAS)}$ </td><td>EN = 1</td><td>On</td><td>Off</td><td>PG = 1 when  $V_{OUT} \geq V_{IT(PG)}$ </td></tr><tr><td>EN = 0</td><td>Off</td><td>On</td><td rowspan="4">PG = 0</td></tr><tr><td> $V_{BIAS} < V_{UVLO(BIAS)} + V_{HYS(BIAS)}$ </td><td rowspan="3">EN = don&#x27;t care</td><td>Off</td><td rowspan="3">On (1)</td></tr><tr><td> $V_{IN} < V_{UVLO\_1,2(IN)} - V_{HYS1,2(IN)}$ </td><td>BIAS = don&#x27;t care</td><td>Off</td></tr><tr><td>IN = don&#x27;t care</td><td> $V_{BIAS} \geq V_{UVLO(BIAS)}$ </td><td>Off</td></tr></table>

(1) The active discharge remains on as long as $\mathsf { V } _ { \mathsf { I N } }   \mathsf { o r }   \mathsf { V } _ { \mathsf { B I A S } }$ provides enough headroom for the discharge circuit to function.

## 7.3.2.2.1 Enable (EN)

The enable signal $( \mathsf { V } _ { \mathsf { E N } } )$ is an active-high digital control that enables the LDO when the enable voltage is past the rising threshold $( \mathsf { V } _ { \mathsf { E N } } \geq \mathsf { V } _ { | \mathsf { H } ( \mathsf { E N } ) } )$ and disables the LDO when the enable voltage is below the falling threshold $( \mathsf { V } _ { \mathsf { E N } } \leq \mathsf { V } _ { \mathsf { L } ( \mathsf { E N } ) } )$ The exact enable threshold is between $\mathsf { V } _ { | \mathsf { H } ( \mathsf { E N } ) }$ and $\mathsf { V } _ { \mathsf { I L } ( \mathsf { E N } ) }$ because EN is a digital control. Connect EN to $\nabla _ { \mathbb { N } }$ if enable functionality is not desired.

## 7.3.2.2.2 Undervoltage Lockout (UVLO) Control

The UVLO circuits respond quickly to glitches on IN or BIAS and attempts to disable the output of the device if either of these rails collapse.

The local input capacitance prevents severe brownouts in most applications; see the Undervoltage Lockout (UVLO) section for more details.

## 7.3.2.2.3 Active Discharge

When either EN or UVLO is low, the device connects a resistor of several hundred ohms from $\mathsf { V _ { O U T } }$ to GND, discharging the output capacitance.

Do not rely on the active discharge circuit for discharging large output capacitors when the input voltage drops below the targeted output voltage. Current flows from the output to the input (reverse current) when $\begin{array} { r } { \mathsf { V } _ { \mathsf { O U T } } > \mathsf { V } _ { \mathsf { I N } } , } \end{array}$ which can cause damage to the device (when $V _ { \mathrm { O U T } } > V _ { \mathrm { I N } } + 0 . 3 V$ ; see the Reverse Current Protection section for more details.

## 7.3.2.3 Power-Good Output (PG)

The PG signal provides an easy solution to meet demanding sequencing requirements because PG signals when the output nears its nominal value. PG can be used to signal other devices in a system when the output voltage is near, at, or above the set output voltage $( \mathsf { V _ { O U T ( n o m ) } } )$ . A simplified schematic is shown in Figure 7-6.

The PG signal is an open-drain digital output that requires a pullup resistor to a voltage source and is active high. The PG circuit sets the PG pin into a high-impedance state to indicate that the power is good.

Using a large feed-forward capacitor $( \mathsf { C } _ { \mathsf { F F } } )$ delays the output voltage and, because the PG circuit monitors the FB pin, the PG signal can indicate a false positive. A simple solution to this scenario is to use an external voltage detector device, such as the [TPS3890](http://www.ti.com/product/TPS3780); see the Feed-Forward Capacitor $( C _ { F F } )$ section for more information.

![](images/page_27_image_body_16.jpg)

<details>
<summary>text_image</summary>

V_BG
V_FB
GND
+
-
V_IN
UVLO_BIAS
UVLO_IN
EN
V_PG
GND
</details>

Figure 7-6. Simplified PG Circuit

## 7.3.3 Internal Protection Features

In many applications, fault events can occur that damage devices in the system. Short circuits and excessive heat are the most common fault events for power supplies. The TPS7A84A implements circuitry to protect the device and its load during these events. Continuously operating in these fault conditions or above a junction temperature of $1 2 5 ^ { \circ } \mathbf { C }$ is not recommended because the long-term reliability of the device is reduced.

## 7.3.3.1 Foldback Current Limit $( l _ { C L } )$

The internal current limit circuit is used to protect the LDO against high load-current faults or shorting events. During a current-limit event, the LDO sources constant current; therefore, the output voltage falls with decreased load impedance. Thermal shutdown can activate during a current limit event because of the high power dissipation typically found in these conditions. To ensure proper operation of the current limit, minimize the inductances to the input and load. Continuous operation in current limit is not recommended.

## 7.3.3.2 Thermal Protection $( T _ { s d } )$

The thermal shutdown circuit protects the LDO against excessive heat in the system, either resulting from current limit or high ambient temperature.

The output of the LDO turns off when the LDO temperature (junction temperature, $\mathsf { T } _ { \mathsf { J } } )$ exceeds the rising thermal shutdown temperature. The output turns on again after $\mathsf { T } _ { \mathsf { J } }$ decreases below the falling thermal shutdown temperature.

A high power dissipation across the device, combined with a high ambient temperature $( \mathsf { T } _ { \mathsf { A } } )$ , can cause $\mathsf { T } _ { \mathsf { J } }$ to be greater than or equal to $\mathsf { T } _ { \mathsf { s d } } ,$ triggering the thermal shutdown and causing the output to fall to 0 V. The LDO can cycle on and off when thermal shutdown is reached under these conditions.

## 7.4 Device Functional Modes

Table 7-3 provides a quick comparison between the regulation and disabled operation.

Table 7-3. Device Functional Modes Comparison

<table><tr><td rowspan="2">OPERATING MODE</td><td colspan="5">PARAMETER</td></tr><tr><td> $V_{IN}$ </td><td> $V_{BIAS}$ </td><td>EN</td><td> $I_{OUT}$ </td><td> $T_J$ </td></tr><tr><td>Regulation(1)</td><td> $V_{IN} > V_{OUT(nom)} + V_{DO}$ </td><td> $V_{BIAS} \geq V_{UVLO(BIAS)}$ (3)</td><td> $V_{EN} > V_{IH(EN)}$ </td><td> $I_{OUT} < I_{CL}$ </td><td> $T_J \leq T_{J(maximum)}$ </td></tr><tr><td>Disabled(2)</td><td> $V_{IN} < V_{UVLO_1,2(IN)}$ </td><td> $V_{BIAS} < V_{UVLO(BIAS)}$ </td><td> $V_{EN} < V_{IL(EN)}$ </td><td></td><td> $T_J > T_{sd}$ </td></tr><tr><td>Current limit operation</td><td></td><td></td><td></td><td> $I_{OUT} \geq I_{CL}$ </td><td></td></tr></table>

(1) All table conditions must be met.

(2) The device is disabled when any condition is met.

(3) V<sub>BIAS</sub> only required for $V _ { \mathrm { I N } } < 1 . 4 V .$

## 7.4.1 Regulation

The device regulates the output to the nominal output voltage when all the conditions in Table 7-3 are met.

## 7.4.2 Disabled

When disabled, the pass device is turned off, the internal circuits are shut down, and the output voltage is actively discharged to ground by an internal resistor from the output to ground. See the Active Discharge section for additional information.

## 8 Application and Implementation

## Note

Information in the following applications sections is not part of the TI component specification, and TI does not warrant its accuracy or completeness. TI’s customers are responsible for determining suitability of components for their purposes, as well as validating and testing their design implementation to confirm system functionality.

## 8.1 Application Information

Successfully implementing an LDO in an application depends on the application requirements. This section discusses key device features and how to best implement them to achieve a reliable design.

## 8.1.1 External Component Selection

## 8.1.1.1 Adjustable Operation

The TPS7A84A can be used either with the internal ANY-OUT network or by using external resistors. Using the ANY-OUT network allows the TPS7A8400A to be programmed from 0.8 V to 3.95 V and from 0.5 V to 2.075 V for the TPS7A8401A. For an output voltage range greater than 2.075 V for the TPS7A8401A and 3.95 V for the TPS7A8400A and up to 5.15 V, external resistors must be used. This configuration is referred to as the adjustable configuration of the TPS7A84A throughout this document. The output voltage is set by two resistors, as shown in Figure 8-1. 0.75% accuracy can be achieved with an external BIAS for $\nabla _ { \mathbb { M } }$ lower than 2.2 V.

![](images/page_29_image_body_14.jpg)

<details>
<summary>text_image</summary>

Optional
Bias
Supply
Input
Supply
CIN
CNR/SS
IN
EN
NR/SS
TPS7A8400(01)A
1.6 V (800mV)
800 mV (400mV)
400 mV (200mV)
200 mV (100mV)
100 mV (50mV)
50 mV (25mV)
GND
BIAS
PG
RPG
OUT
SNS
FB
R1
CFF
COUT
To Load
R2
CBIAS
</details>

Figure 8-1. Adjustable Operation

$\mathsf { R } _ { 1 }$ and $\mathsf { R } _ { 2 }$ can be calculated for any output voltage range using Equation 1. This resistive network must provide a current equal to or greater than 5 μA for dc accuracy. TI recommends using an $\mathsf { R } _ { 1 }$ approximately 12 kΩ to optimize the noise and PSRR.

$$
V _ {O U T} = V _ {N R / S S} \times (1 + R _ {1} / R _ {2}) \tag {1}
$$

Table 8-1 shows the resistor combinations required to achieve several common rails using standard 1%- tolerance resistors.

Table 8-1. Recommended Feedback-Resistor Values (TPS7A8400A) (1)

<table><tr><td rowspan="2">TARGETED OUTPUT VOLTAGE (V)</td><td colspan="2">FEEDBACK RESISTOR VALUES</td><td rowspan="2">CALCULATED OUTPUT VOLTAGE (V)</td></tr><tr><td> $R_1$ (kΩ)</td><td> $R_2$ (kΩ)</td></tr><tr><td>0.9</td><td>12.4</td><td>100</td><td>0.899</td></tr><tr><td>0.95</td><td>12.4</td><td>66.5</td><td>0.949</td></tr><tr><td>1.00</td><td>12.4</td><td>49.9</td><td>0.999</td></tr><tr><td>1.10</td><td>12.4</td><td>33.2</td><td>1.099</td></tr><tr><td>1.20</td><td>12.4</td><td>24.9</td><td>1.198</td></tr><tr><td>1.50</td><td>12.4</td><td>14.3</td><td>1.494</td></tr><tr><td>1.80</td><td>12.4</td><td>10</td><td>1.798</td></tr><tr><td>1.90</td><td>12.1</td><td>8.87</td><td>1.89</td></tr><tr><td>2.50</td><td>12.4</td><td>5.9</td><td>2.48</td></tr><tr><td>2.85</td><td>12.1</td><td>4.75</td><td>2.838</td></tr><tr><td>3.00</td><td>12.1</td><td>4.42</td><td>2.990</td></tr><tr><td>3.30</td><td>11.8</td><td>3.74</td><td>3.324</td></tr><tr><td>3.60</td><td>12.1</td><td>3.48</td><td>3.582</td></tr><tr><td>4.5</td><td>11.8</td><td>2.55</td><td>4.502</td></tr><tr><td>5.00</td><td>12.4</td><td>2.37</td><td>4.985</td></tr></table>

(1) $\mathsf { R } _ { 1 }$ is connected from OUT to FB; $\mathsf { R } _ { 2 }$ is connected from FB to GND.

Table 8-2. Recommended Feedback-Resistor Values (TPS7A8401A) (1)

<table><tr><td rowspan="2">TARGETED OUTPUT VOLTAGE (V)</td><td colspan="2">FEEDBACK RESISTOR VALUES</td><td rowspan="2">CALCULATED OUTPUT VOLTAGE (V)</td></tr><tr><td> $R_1$ (kΩ)</td><td> $R_2$ (kΩ)</td></tr><tr><td>0.6</td><td>11</td><td>54.9</td><td>0.600</td></tr><tr><td>0.7</td><td>10.2</td><td>25.5</td><td>0.700</td></tr><tr><td>0.75</td><td>10</td><td>20</td><td>0.750</td></tr><tr><td>0.8</td><td>10.7</td><td>17.8</td><td>0.800</td></tr><tr><td>0.9</td><td>11</td><td>13.7</td><td>0.901</td></tr><tr><td>1.0</td><td>9.09</td><td>9.09</td><td>1.000</td></tr><tr><td>1.05</td><td>11</td><td>10</td><td>1.050</td></tr><tr><td>1.1</td><td>10.7</td><td>8.87</td><td>1.103</td></tr><tr><td>1.2</td><td>9.31</td><td>6.65</td><td>1.200</td></tr><tr><td>1.5</td><td>11</td><td>5.49</td><td>1.502</td></tr><tr><td>1.8</td><td>10.2</td><td>3.92</td><td>1.801</td></tr><tr><td>3.30</td><td>10.7</td><td>1.91</td><td>3.301</td></tr><tr><td>5.00</td><td>10.2</td><td>1.13</td><td>5.013</td></tr></table>

## 8.1.1.2 ANY-OUT Programmable Output Voltage

The TPS7A84A can use either external resistors or the internally-matched ANY-OUT feedback resistor network to set output voltage. The ANY-OUT resistors are accessible via pin 2 and pins 5 to 11 and are used to program the regulated output voltage. Each pin is can be connected to ground (active) or left open (floating), or connected to SNS. ANY-OUT programming is set by Equation 2 as the sum of the internal reference voltage $(V_{NR/SS}=0.8V)$ plus the accumulated sum of the respective voltages assigned to each active pin; that is, for the TPS7A8400A, 50mV (pin 5), 100mV (pin 6), 200mV (pin 7), 400mV (pin 9), 800mV (pin 10), or 1.6V (pin 11), and for the TPS7A8401A, 25mV (pin 5), 50mV (pin 6), 100mV (pin 7), 200mV (pin 9), 400mV (pin 10), or 800mV (pin 11). Table 8-3 summarizes these voltage values associated with each active pin setting for reference. By leaving all program pins open or floating, the output is thereby programmed to the minimum possible output voltage equal to $\nabla _ { \mathsf { F B } }$

$$
V _ {\text {OUT}} = V _ {\text {NR / SS}} + (\Sigma \text {ANY - OUT Pins to Ground}) \tag {2}
$$

Table 8-3. ANY-OUT Programmable Output Voltage (RGR Package)

| ANY-OUT PROGRAM PINS (Active Low) | ADDITIVE OUTPUT VOLTAGE LEVEL (TPS7A8400A) | ADDITIVE OUTPUT VOLTAGE LEVEL (TPS7A8401A) |
| --- | --- | --- |
| Pin 5 | 50 mV | 25 mV |
| Pin 6 | 100 mV | 50 mV |
| Pin 7 | 200 mV | 100 mV |
| Pin 9 | 400 mV | 200 mV |
| Pin 10 | 800 mV | 400 mV |
| Pin 11 | 1.6 V | 800 mV |

Table 8-4 and Table 8-5 provide a full list of target output voltages and corresponding pin settings when the ANY-OUT pins are only tied to ground or left floating. The voltage setting pins have a binary weight; therefore, the output voltage can be programmed to any value from 0.8 V to 3.95 V in 50-mV steps for the TPS7A8400A and from 0.5 V to 2.075 V for the TPS7A8401A in 25-mV steps when tying these pins to ground. There are several alternative ways to set the output voltage. The program pins can be driven using external general-purpose input/ output pins $( \mathsf { G P I O s } )$ , manually connected using 0-Ω resistors (or left open), or hardwired by the given layout of the printed circuit board (PCB) to set the ANY-OUT voltage. As with the adjustable operation, the output voltage is set according to Equation 3 except that $\mathsf { R } _ { 1 }$ and $\mathsf { R } _ { 2 }$ are internally integrated and matched for higher accuracy. Tying any of the ANY-OUT pins to SNS can increase the resolution of the internal feedback network by lowering the value of $\mathsf { R } _ { 1 }$ . See the Increasing ANY-OUT Resolution for LILO Conditions section for additional information.

$$
V _ {O U T} = V _ {N R / S S} \times (1 + R _ {1} / R _ {2}) \tag {3}
$$

## Note

For output voltages greater than 3.95 V, use a traditional adjustable configuration (see the Adjustable Operation section).

Table 8-4. TPS7A8400A User-Configurable Output Voltage Settings

| $V_{OUT(NOM)} (V)$ | 50mV | 100mV | 200mV | 400mV | 800mV | 1.6V | $V_{OUT(NOM)} (V)$ | 50mV | 100mV | 200mV | 400mV | 800mV | 1.6V |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.80 | Open | Open | Open | Open | Open | Open | 2.40 | Open | Open | Open | Open | Open | GND |
| 0.85 | GND | Open | Open | Open | Open | Open | 2.45 | GND | Open | Open | Open | Open | GND |
| 0.90 | Open | GND | Open | Open | Open | Open | 2.50 | Open | GND | Open | Open | Open | GND |
| 0.95 | GND | GND | Open | Open | Open | Open | 2.55 | GND | GND | Open | Open | Open | GND |
| 1.00 | Open | Open | GND | Open | Open | Open | 2.60 | Open | Open | GND | Open | Open | GND |
| 1.05 | GND | Open | GND | Open | Open | Open | 2.65 | GND | Open | GND | Open | Open | GND |
| 1.10 | Open | GND | GND | Open | Open | Open | 2.70 | Open | GND | GND | Open | Open | GND |
| 1.15 | GND | GND | GND | Open | Open | Open | 2.75 | GND | GND | GND | Open | Open | GND |
| 1.20 | Open | Open | Open | GND | Open | Open | 2.80 | Open | Open | Open | GND | Open | GND |
| 1.25 | GND | Open | Open | GND | Open | Open | 2.85 | GND | Open | Open | GND | Open | GND |
| 1.30 | Open | GND | Open | GND | Open | Open | 2.90 | Open | GND | Open | GND | Open | GND |
| 1.35 | GND | GND | Open | GND | Open | Open | 2.95 | GND | GND | Open | GND | Open | GND |
| 1.40 | Open | Open | GND | GND | Open | Open | 3.00 | Open | Open | GND | GND | Open | GND |
| 1.45 | GND | Open | GND | GND | Open | Open | 3.05 | GND | Open | GND | GND | Open | GND |
| 1.50 | Open | GND | GND | GND | Open | Open | 3.10 | Open | GND | GND | GND | Open | GND |
| 1.55 | GND | GND | GND | GND | Open | Open | 3.15 | GND | GND | GND | GND | Open | GND |
| 1.60 | Open | Open | Open | Open | GND | Open | 3.20 | Open | Open | Open | Open | GND | GND |
| 1.65 | GND | Open | Open | Open | GND | Open | 3.25 | GND | Open | Open | Open | GND | GND |
| 1.70 | Open | GND | Open | Open | GND | Open | 3.30 | Open | GND | Open | Open | GND | GND |
| 1.75 | GND | GND | Open | Open | GND | Open | 3.35 | GND | GND | Open | Open | GND | GND |
| 1.80 | Open | Open | GND | Open | GND | Open | 3.40 | Open | Open | GND | Open | GND | GND |
| 1.85 | GND | Open | GND | Open | GND | Open | 3.45 | GND | Open | GND | Open | GND | GND |
| 1.90 | Open | GND | GND | Open | GND | Open | 3.50 | Open | GND | GND | Open | GND | GND |
| 1.95 | GND | GND | GND | Open | GND | Open | 3.55 | GND | GND | GND | Open | GND | GND |
| 2.00 | Open | Open | Open | GND | GND | Open | 3.60 | Open | Open | Open | GND | GND | GND |
| 2.05 | GND | Open | Open | GND | GND | Open | 3.65 | GND | Open | Open | GND | GND | GND |
| 2.10 | Open | GND | Open | GND | GND | Open | 3.70 | Open | GND | Open | GND | GND | GND |
| 2.15 | GND | GND | Open | GND | GND | Open | 3.75 | GND | GND | Open | GND | GND | GND |
| 2.20 | Open | Open | GND | GND | GND | Open | 3.80 | Open | Open | GND | GND | GND | GND |
| 2.25 | GND | Open | GND | GND | GND | Open | 3.85 | GND | Open | GND | GND | GND | GND |
| 2.30 | Open | GND | GND | GND | GND | Open | 3.90 | Open | GND | GND | GND | GND | GND |
| 2.35 | GND | GND | GND | GND | GND | Open | 3.95 | GND | GND | GND | GND | GND | GND |

Table 8-5. TPS7A8401A User-Configurable Output Voltage Settings

| $V_{OUT(NOM)} (V)$ | 25mV | 50mV | 100mV | 200mV | 400mV | 800mV | $V_{OUT(NOM)} (V)$ | 25mV | 50mV | 100mV | 200mV | 400mV | 800mV |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.500 | Open | Open | Open | Open | Open | Open | 1.300 | Open | Open | Open | Open | Open | GND |
| 0.525 | GND | Open | Open | Open | Open | Open | 1.325 | GND | Open | Open | Open | Open | GND |
| 0.550 | Open | GND | Open | Open | Open | Open | 1.350 | Open | GND | Open | Open | Open | GND |
| 0.575 | GND | GND | Open | Open | Open | Open | 1.375 | GND | GND | Open | Open | Open | GND |
| 0.600 | Open | Open | GND | Open | Open | Open | 1.400 | Open | Open | GND | Open | Open | GND |
| 0.625 | GND | Open | GND | Open | Open | Open | 1.425 | GND | Open | GND | Open | Open | GND |
| 0.650 | Open | GND | GND | Open | Open | Open | 1.450 | Open | GND | GND | Open | Open | GND |
| 0.675 | GND | GND | GND | Open | Open | Open | 1.475 | GND | GND | GND | Open | Open | GND |
| 0.700 | Open | Open | Open | GND | Open | Open | 1.500 | Open | Open | Open | GND | Open | GND |
| 0.725 | GND | Open | Open | GND | Open | Open | 1.525 | GND | Open | Open | GND | Open | GND |
| 0.750 | Open | GND | Open | GND | Open | Open | 1.550 | Open | GND | Open | GND | Open | GND |
| 0.775 | GND | GND | Open | GND | Open | Open | 1.575 | GND | GND | Open | GND | Open | GND |
| 0.800 | Open | Open | GND | GND | Open | Open | 1.600 | Open | Open | GND | GND | Open | GND |
| 0.825 | GND | Open | GND | GND | Open | Open | 1.625 | GND | Open | GND | GND | Open | GND |
| 0.850 | Open | GND | GND | GND | Open | Open | 1.650 | Open | GND | GND | GND | Open | GND |
| 0.875 | GND | GND | GND | GND | Open | Open | 1.675 | GND | GND | GND | GND | Open | GND |
| 0.900 | Open | Open | Open | Open | GND | Open | 1.700 | Open | Open | Open | Open | GND | GND |
| 0.925 | GND | Open | Open | Open | GND | Open | 1.725 | GND | Open | Open | Open | GND | GND |
| 0.950 | Open | GND | Open | Open | GND | Open | 1.750 | Open | GND | Open | Open | GND | GND |
| 0.975 | GND | GND | Open | Open | GND | Open | 1.775 | GND | GND | Open | Open | GND | GND |
| 1.000 | Open | Open | GND | Open | GND | Open | 1.800 | Open | Open | GND | Open | GND | GND |
| 1.025 | GND | Open | GND | Open | GND | Open | 1.825 | GND | Open | GND | Open | GND | GND |
| 1.050 | Open | GND | GND | Open | GND | Open | 1.850 | Open | GND | GND | Open | GND | GND |
| 1.075 | GND | GND | GND | Open | GND | Open | 1.875 | GND | GND | GND | Open | GND | GND |
| 1.100 | Open | Open | Open | GND | GND | Open | 1.900 | Open | Open | Open | GND | GND | GND |
| 1.125 | GND | Open | Open | GND | GND | Open | 1.925 | GND | Open | Open | GND | GND | GND |
| 1.150 | Open | GND | Open | GND | GND | Open | 1.950 | Open | GND | Open | GND | GND | GND |
| 1.175 | GND | GND | Open | GND | GND | Open | 1.975 | GND | GND | Open | GND | GND | GND |
| 1.200 | Open | Open | GND | GND | GND | Open | 2.000 | Open | Open | GND | GND | GND | GND |
| 1.225 | GND | Open | GND | GND | GND | Open | 2.025 | GND | Open | GND | GND | GND | GND |
| 1.250 | Open | GND | GND | GND | GND | Open | 2.050 | Open | GND | GND | GND | GND | GND |
| 1.275 | GND | GND | GND | GND | GND | Open | 2.075 | GND | GND | GND | GND | GND | GND |

## 8.1.1.3 ANY-OUT Operation

Considering the use of the ANY-OUT internal network (where the unit resistance of 1R, see , is equal to 6.05 kΩ) the output voltage is set by grounding the appropriate control pins, as shown in Figure 8-2. When grounded, all control pins add a specific voltage on top of the internal reference voltage $(V_{NR/SS}=0.8V)$ . The output voltage can be calculated by Equation 4 and Equation 5. Figure 8-2 and Figure 8-3 show a 0.9-V output voltage, respectively, that provide an example of the circuit usage with and without bias voltage.

![](images/page_34_image_body_8.jpg)

<details>
<summary>text_image</summary>

Bias
Supply
CBIAS
VIN
CIN
CNR/SS
IN
EN
BIAS
NR/SS
TPS7A8400A
1.6 V
800 mV
400 mV
200 mV
100 mV
50 mV
GND
PG
RPG
OUT
SNS
FB
CFF
COUT
3.3 VOUT
To Load
</details>

Figure 8-2. ANY-OUT Configuration Circuit (TPS7A8400A) (3.3-V Output, No External Bias)

$$
V _ {\text {OUT(nom)}} = V _ {\text {NR/SS}} + 1. 6 \mathrm{V} + 0. 8 \mathrm{V} + 0. 1 \mathrm{V} = 0. 8 \mathrm{V} + 1. 6 \mathrm{V} + 0. 8 \mathrm{V} + 0. 1 \mathrm{V} = 3. 3 \mathrm{V} \tag {4}
$$

![](images/page_34_image_body_11.jpg)

<details>
<summary>text_image</summary>

Bias
Supply
CBIAS
1.2 VIN
CIN
CNR/SS
IN
EN
BIAS
NR/SS
TPS7A8400(01)A
1.6 V (0.8 V)
800 mV(400 mV)
400 mV (200 mV)
200 mV (100 mV)
100 mV (50 mV)
50 mV (25 mV)
GND
PG
RPG
OUT
SNS
FB
CFF
TPS7A8400A: 0.9 VOUT
TPS7A8401A: 0.55 VOUT
To Digital Load
ANYOUT
Used to set
voltage
</details>

Figure 8-3. ANY-OUT Configuration Circuit (0.9-V, 0.55-V Output with Bias)

$$
V _ {\text {OUT(nom)}} = V _ {\text {NR/SS}} + 0. 1 \mathrm{V} = 0. 8 \mathrm{V} + 0. 1 \mathrm{V} = 0. 9 \mathrm{V} \tag {5}
$$

## 8.1.1.4 Increasing ANY-OUT Resolution for LILO Conditions

As with the adjustable operation, the output voltage is set according to Equation 3, except that $\mathsf { R } _ { 1 }$ and $\mathsf { R } _ { 2 }$ are internally integrated and matched for higher accuracy. Tying any of the ANY-OUT pins to SNS can increase the resolution of the internal feedback network by lowering the value of $\mathsf { R } _ { 1 }$ . One of the more useful pin combinations is to tie the 800mV pin to SNS, which reduces the resolution by 50% to 25 mV but limits the range. The new ANY-OUT ranges are 0.8 V to 1.175 V and 1.6 V to 1.975 V. The new additive output voltage levels are listed in Table 8-6.

Table 8-6. ANY-OUT Programmable Output Voltage With 800 mV Tied to SNS (TPS7A8400A)

| ANY-OUT PROGRAM PINS (Active Low) | ADDITIVE OUTPUT VOLTAGE LEVEL |
| --- | --- |
| Pin 5 (50mV) | 25 mV |
| Pin 6 (100mV) | 50 mV |
| Pin 7 (200mV) | 100 mV |
| Pin 9 (400mV) | 200 mV |
| Pin 11 (1.6V) | 800 V |

## 8.1.1.5 Current Sharing

There are two main current sharing implementations:

1. Through the use of external operational amplifiers. For more details, see the [Current-Sharing Dual LDOs](http://www.ti.com/tool/TIDA-00270) and [6 A Current-Sharing Dual LDO reference guides](https://www.ti.com/lit/pdf/TIDU421).
2. Through the use of external ballast resistors. For more details of this implementation, see the [High-Current Low-Noise Parallel LDO reference design](http://www.ti.com/tool/TIDA-01232).

## 8.1.1.6 Recommended Capacitor Types

The TPS7A84A is designed to be stable using low equivalent series resistance (ESR) ceramic capacitors at the input, output, and noise-reduction pin (NR/SS). Multilayer ceramic capacitors have become the industry standard for these types of applications and are recommended, but must be used with good judgment. Ceramic capacitors that employ X7R-, X5R-, and COG-rated dielectric materials provide relatively good capacitive stability across temperature, whereas the use of Y5V-rated capacitors is discouraged because of large variations in capacitance.

Regardless of the ceramic capacitor type selected, ceramic capacitance varies with operating voltage and temperature; derate ceramic capacitors by at least 50%. The input and output capacitors recommended herein account for a capacitance derating of approximately 50%, but at high $\nabla _ { \mathbb { M } }$ and $\mathsf { V _ { O U T } }$ conditions (for example, $\nabla _ { \mathbb { M } }$ = 5.6 V to $V_{\mathrm{OUT}} = 5.15    V$ the derating can be greater than 50% and must be taken into consideration.

## 8.1.1.7 Input and Output Capacitor Requirements $\langle C _ { I N }$ and C<sub>OUT</sub>)

The TPS7A84A is designed and characterized for operation with ceramic capacitors of 47 µF or greater (22 μF or greater of capacitance) at the output and 10 µF or greater (5 μF or greater of capacitance) at the input. Using at least a 47-µF capacitor is highly recommended at the input to minimize input impedance. Place the input and output capacitors as near as practical to the respective input and output pins to minimize trace parasitic. If the trace inductance from the input supply to the TPS7A84A is high, a fast current transient can cause $\nabla _ { \mathbb { M } }$ to ring above the absolute maximum voltage rating and damage the device. This situation can be mitigated by additional input capacitors to dampen the ringing and to keep it below the device absolute maximum ratings.

A combination of multiple output capacitors boosts the high-frequency PSRR as shown in several of the PSRR curves. The combination of one 0805-sized, 47-µF ceramic capacitor in parallel with two 0805-sized,

10-µF ceramic capacitors with a sufficient voltage rating in conjunction with the PSRR boost circuit optimizes PSRR for the frequency range of 400 kHz to 700 kHz, a typical range for dc-dc supply switching frequency. This 47-µF || 10-µF || 10-µF combination also ensures that at high input voltage and high output voltage configurations, the minimum effective capacitance is met. Many 0805-sized, 47-µF ceramic capacitors have a voltage derating of approximately 60% to 80% at 5.15 V, so the addition of the two 10-µF capacitors ensures that the capacitance is at or above 25 µF.

## 8.1.1.8 Feed-Forward Capacitor (C<sub>FF</sub>)

Although a feed-forward capacitor $( \mathbb { C } _ { \mathsf { F F } } )$ from the FB pin to the OUT pin is not required to achieve stability, a 10-nF external feed-forward capacitor optimizes the transient, noise, and PSRR performance. A higher capacitance $\mathsf { C } _ { \mathsf { F F } }$ can be used; however, the start-up time is longer, and the PG signal can incorrectly indicate that the output voltage is settled. For a detailed description, see [Pros and Cons of Using a Feed-Forward Capacitor with a Low Dropout Regulator](https://www.ti.com/lit/pdf/SBVA042).

## 8.1.1.9 Noise-Reduction and Soft-Start Capacitor $( C _ { N R / S S } )$

The TPS7A84A features a programmable, monotonic, voltage-controlled soft-start that is set with an external capacitor $( C _ { \mathsf { N R / S S } } )$ .The use of an external $\mathbf { C } _ { \mathsf { N R / S S } }$ is highly recommended, especially to minimize in-rush current into the output capacitors. This soft-start eliminates power-up initialization problems when powering fieldprogrammable gate arrays (FPGAs), digital signal processors (DSPs), or other processors. The controlled voltage ramp of the output also reduces peak in-rush current during start-up, minimizing start-up transients to the input power bus.

To achieve a monotonic start-up, the TPS7A84A error amplifier tracks the voltage ramp of the external soft-start capacitor until the voltage approaches the internal reference. The soft-start ramp time depends on the soft-start charging current $( \vert _ { \mathsf { N R } / \mathsf { S S } } )$ , the soft-start capacitance $( C _ { \mathsf { N R / S S } } )$ , and the internal reference $( V _ { \mathsf { N R / S S } } )$ . Soft-start ramp time can be calculated with Equation 6:

$$
t _ {S S} = \left(V _ {N R / S S} \times C _ {N R / S S}\right) / I _ {N R / S S} \tag {6}
$$

I<sub>NR</sub>/SS is provided in the Electrical Characteristics: General table in the Specifications section.

The noise-reduction capacitor, in conjunction with the noise-reduction resistor, forms a low-pass filter (LPF) that filters out the noise from the reference before being gained up with the error amplifier, thereby reducing the device noise floor. The LPF is a single-pole filter and the cutoff frequency can be calculated with Equation 7. The typical value of R<sub>NR</sub>/SS is 250 kΩ. Increasing the C<sub>NR</sub>/SS capacitor has a greater affect because the output voltage increases when the noise from the reference is gained up even more at higher output voltages. For lownoise applications, a 10-nF to 1-µF $\mathbf { C } _ { \mathsf { N R / S S } }$ is recommended. Note that as a $\mathbf { C } _ { \mathsf { N R / S S } }$ capacitor gets larger, the capacitor leakage will increase causing longer than expected start-up time.

$$
\mathrm{f} _ {\text {cutoff}} = 1 / \left(2 \times \pi \times \mathrm{R} _ {\mathrm{NR/SS}} \times \mathrm{C} _ {\mathrm{NR/SS}}\right) \tag {7}
$$

## 8.1.2 Start-Up

## 8.1.2.1 Circuit Soft-Start Control (NR/SS)

Each output of the device features a user-adjustable, monotonic, voltage-controlled soft-start that is set with an external capacitor (C<sub>NR</sub>/SS). This soft-start eliminates power-up initialization problems when powering fieldprogrammable gate arrays (FPGAs), digital signal processors (DSPs), or other processors. The controlled voltage ramp of the output also reduces peak inrush current during start-up, thus minimizing start-up transients to the input power bus.

The output voltage $( \mathsf { V } _ { \mathsf { O U T } } )$ rises proportionally to $\mathsf { V _ { N R / S S ^ { \prime } } }$ dur<sup>ing</sup> start-up as the LDO regulates so that the feedback voltage equals the NR/SS voltage $( V _ { \mathrm { F B } } = V _ { \mathrm { N R / S S } } )$ . As such, the time required for $\mathsf { V } _ { \mathsf { N R / S S } }$ to reach its nominal value determines the rise time of $\mathsf { V _ { O U T } }$ (start-up time).

Not using a noise-reduction capacitor on the NR/SS pin may result in output voltage overshoot of approximately 10%. Using a capacitor on the NR/SS pin minimizes the overshoot.

Values for the soft-start charging currents are provided in the Electrical Characteristics: General table in the Specifications section.

## 8.1.2.1.1 Inrush Current

Inrush current is defined as the current into the LDO at the IN pin during start-up. Inrush current then consists primarily of the sum of load current and the current used to charge the output capacitor. This current is difficult to measure because the input capacitor must be removed, which is not recommended. However, this soft-start current can be estimated by Equation 8:

$$
\mathrm{I} _ {\text {OUT}} (\mathrm{t}) = \left(\frac {\mathrm{C} _ {\text {OUT}} \times \mathrm{dV} _ {\text {OUT}} (\mathrm{t})}{\mathrm{dt}}\right) + \left(\frac {\mathrm{V} _ {\text {OUT}} (\mathrm{t})}{\mathrm{R} _ {\text {LOAD}}}\right) \tag {8}
$$

where:

$\mathsf { V _ { O U T } ( t ) }$ is the instantaneous output voltage of the turnon ramp
$\mathsf { d V _ { O U T } ( t ) }   /$ dt is the slope of the $\mathsf { V _ { O U T } }$ ramp
$\mathsf { R } _ { \mathsf { L O A D } }$ is the resistive load impedance

## 8.1.2.2 Undervoltage Lockout (UVLO)

The UVLO circuits ensure that the device stays disabled before its input or bias supplies reach the minimum operational voltage range, and ensures that the device properly shuts down when either the input or bias supply collapses.

Figure 8-4 and Table 8-7 explain one of the UVLO circuits being triggered to various input voltage events, assuming $V _ { \mathsf { E N } } \geq V _ { | \mathsf { H } ( \mathsf { E N } ) | }$

![](images/page_37_chart_body_17.jpg)

<details>
<summary>line</summary>

| Signal | State |
| --- | --- |
| UVLO Rising Threshold | High (Green) |
| UVLO Hysteresis | Low (Red) |
| V_IN | Rising from low to high, then falling back to low |
| V_OUT | Rising from low to high, then falling back to low |
</details>

Figure 8-4. Typical UVLO Operation

Table 8-7. Typical UVLO Operation Description

| REGION | EVENT | $V_{OUT}$ STATUS | COMMENT |
| --- | --- | --- | --- |
| A | Turnon, $V_{IN} \geq V_{UVLO\_1,2(IN)}$ and $V_{BIAS} \geq V_{UVLO(BIAS)}$ | Off | Start-up |
| B | Regulation | On | Regulates to target $V_{OUT}$ |
| C | Brownout, $V_{IN} \geq V_{UVLO\_1,2(IN)} - V_{HYS\_1,2(IN)}$or $V_{BIAS} \geq V_{UVLO(BIAS)} - V_{HYS(BIAS)}$ | On | The output can fall out of regulation but the device is still enabled. |
| D | Regulation | On | Regulates to target $V_{OUT}$ |
| E | Brownout, $V_{IN} < V_{UVLO\_1,2(IN)} - V_{HYS\_1,2(IN)}$or $V_{BIAS} \geq V_{UVLO(BIAS)} - V_{HYS(BIAS)}$ | Off | The device is disabled and the output falls because of the load and active discharge circuit. The device is reenabled when the UVLO fault is removed when either the IN or BIAS UVLO rising threshold is reached by the input or bias voltage and a normal start-up then follows. |
| F | Regulation | On | Regulates to target $V_{OUT}$ |
| G | Turnoff, $V_{IN} < V_{UVLO\_1,2(IN)} - V_{HYS\_1,2(IN)}$or $V_{BIAS} < V_{UVLO(BIAS)} - V_{HYS(BIAS)}$ | Off | The output falls because of the load and active discharge circuit. |

Similar to many other LDOs with this feature, the UVLO circuits take a few microseconds to fully assert. During this time, a downward line transient below approximately 0.8 V causes the UVLO to assert for a short time; however, the UVLO circuits do not have enough stored energy to fully discharge the internal circuits inside of the device. When the UVLO circuits are not given enough time to fully discharge the internal nodes, the outputs are not fully disabled.

The effect of the downward line transient can be mitigated by using a larger input capacitor to increase the fall time of the input supply when operating near the minimum $\nabla _ { \mathbb { M } } .$

## 8.1.2.3 Power-Good (PG) Function

The PG circuit monitors the voltage at the feedback pin to indicate the status of the output voltage. The PG circuit asserts whenever FB, $\nabla _ { \mathbb { M } } ,$ or EN are below their thresholds. The PG operation versus the output voltage is shown in Figure 8-5, which is described by Table 8-8.

![](images/page_38_image_body_8.jpg)

<details>
<summary>text_image</summary>

PG Rising Threshold
PG Falling Threshold
VOUT
PG
A→B→C→D→E→F→G
</details>

Figure 8-5. Typical PG Operation

Table 8-8. Typical PG Operation Description

<table><tr><td>REGION</td><td>EVENT</td><td>PG STATUS</td><td>FB VOLTAGE</td></tr><tr><td>A</td><td>Turnon</td><td>0</td><td> $V_{FB} < V_{IT(PG)} + V_{HYS(PG)}$ </td></tr><tr><td>B</td><td>Regulation</td><td>Hi-Z</td><td rowspan="3"> $V_{FB} \geq V_{IT(PG)}$ </td></tr><tr><td>C</td><td>Output voltage dip</td><td>Hi-Z</td></tr><tr><td>D</td><td>Regulation</td><td>Hi-Z</td></tr><tr><td>E</td><td>Output voltage dip</td><td>0</td><td> $V_{FB} < V_{IT(PG)}$ </td></tr><tr><td>F</td><td>Regulation</td><td>Hi-Z</td><td> $V_{FB} \geq V_{IT(PG)}$ </td></tr><tr><td>G</td><td>Turnoff</td><td>0</td><td> $V_{FB} < V_{IT(PG)}$ </td></tr></table>

The PG pin is open-drain, and connecting a pullup resistor to an external supply enables others devices to receive Power Good as a logic signal that can be used for sequencing. Make sure that the external pullup supply voltage results in a valid logic signal for the receiving device or devices.

To ensure proper operation of the PG circuit, the pullup resistor value must be from 10 kΩ and 100 kΩ. The lower limit of 10 kΩ results from the maximum pulldown strength of the PG transistor, and the upper limit of 100 kΩ results from the maximum leakage current at the PG node. If the pullup resistor is outside of this range, then the PG signal may not read a valid digital logic level.

Using a large $\mathbb { C } _ { \mathsf { F F } }$ with a small C<sub>NR</sub>/SS causes the PG signal to incorrectly indicate that the output voltage has settled during turnon. The $\mathsf { C } _ { \mathsf { F F } }$ time constant must be greater than the soft-start time constant to ensure proper operation of the PG during start-up. For a detailed description, see [Pros and Cons of Using a Feed-Forward Capacitor with a Low Dropout Regulator](https://www.ti.com/lit/pdf/SBVA042).

The state of PG is only valid when the device operates above the minimum supply voltage. During short brownout events and at light loads, PG does not assert because the output voltage (therefore $\mathbf { \check { V } } _ { \mathsf { F B } } )$ is sustained by the output capacitance.

## 8.1.3 AC and Transient Performance

LDO ac performance includes power-supply-rejection ratio, output-current transient response, and output noise. These metrics are primarily a function of open-loop gain, bandwidth, and phase margin that control the closedloop input and output impedance of the LDO. The output noise is primarily a result of the reference and error amplifier noise.

## 8.1.3.1 Power-Supply Rejection Ratio (PSRR)

PSRR is a measure of how well the LDO control loop rejects signals from $\nabla _ { \mathbb { M } }$ to $\mathsf { V _ { O U T } }$ across the frequency spectrum (usually 10 Hz to 10 MHz). Equation 9 gives the PSRR calculation as a function of frequency for the input signal $[ \mathsf { V } _ { | \mathsf { N } } ( \mathsf { f } ) ]$ and output signal [V<sub>OUT</sub>(f)].

$$
P S R R (d B) = 2 0 L o g _ {1 0} \left(\frac {V _ {I N} (f)}{V _ {O U T} (f)}\right) \tag {9}
$$

Even though PSRR is a loss in signal amplitude, PSRR is shown as positive values in decibels (dB) for convenience.

A simplified diagram of PSRR versus frequency is shown in Figure 8-6.

![](images/page_39_chart_body_13.jpg)

<details>
<summary>area</summary>

| Frequency Band | Description |
| --- | --- |
| Sub 10 Hz | Band Gap |
| Band-Gap RC Filter | Band-Gap RC Filter |
| Error Amplifier, Flat-Gain Region | Error Amplifier, Flat-Gain Region |
| Error Amplifier, Gain Roll-Off | Error Amplifier, Gain Roll-Off |
</details>

Figure 8-6. Power-Supply Rejection Ratio Diagram

An LDO is often employed not only as a dc-dc regulator, but also to provide exceptionally clean power-supply voltages that exhibit ultra-low noise and ripple to sensitive system components. This usage is especially true for the TPS7A84A.

The TPS7A84A features an innovative circuit to boost the PSRR from 200 kHz to 1 MHz; see Figure 6-1. To achieve the maximum benefit of this PSRR boost circuit, TI recommends using a capacitor with a minimum impedance in the 100-kHz to 1-MHz band.

## 8.1.3.2 Output Voltage Noise

The TPS7A84A is designed for system applications where minimizing noise on the power-supply rail is critical to system performance. For example, the TPS7A84A can be used in a phase-locked loop (PLL)-based clocking circuit can be used for minimum phase noise, or in test and measurement systems where even small powersupply noise fluctuations reduce system dynamic range.

LDO noise is defined as the internally-generated intrinsic noise created by the semiconductor circuits alone. This noise is the sum of various types of noise (such as shot noise associated with current-through-pin junctions, thermal noise caused by thermal agitation of charge carriers, flicker noise, or 1/f noise and dominates at lower frequencies as a function of 1/f). Figure 8-7 shows a simplified output voltage noise density plot versus frequency.

![](images/page_40_chart_body_5.jpg)

<details>
<summary>area</summary>

| Feature | Description |
| --- | --- |
| Y-axis | Output Voltage Noise Density \((nV/\sqrt{Hz})\) |
| X-axis | Frequency (Hz) |
| Red Area | Measurement Noise Floor |
| Blue Area | Integrated Noise From Band-Gap and Error Amplifier |
| Top Line | 1/f Noise |
| Middle Line | Wide-Band Noise |
| Bottom Line | Noise Gain Roll-Off |
| Right Arrow 1 | Charge Pump Spurs |
| Right Arrow 2 | High Level Spur |
</details>

Figure 8-7. Output Voltage Noise Diagram

For further details, see the [How to Measure LDO Noise](https://www.ti.com/lit/pdf/SLYY076) white paper.

## 8.1.3.3 Optimizing Noise and PSRR

The ultra-low noise floor and PSRR of the device can be improved in several ways, as described in Table 8-9.

Table 8-9. Effect of Various Parameters on AC Performance (1) (2)

<table><tr><td rowspan="2">PARAMETER</td><td colspan="3">NOISE</td><td colspan="3">PSRR</td></tr><tr><td>LOW-FREQUENCY</td><td>MID-FREQUENCY</td><td>HIGH-FREQUENCY</td><td>LOW-FREQUENCY</td><td>MID-FREQUENCY</td><td>HIGH-FREQUENCY</td></tr><tr><td> $C_{NR/SS}$ </td><td>+++</td><td>No effect</td><td>No effect</td><td>+++</td><td>+</td><td>No effect</td></tr><tr><td> $C_{FF}$ </td><td>++</td><td>+++</td><td>+</td><td>++</td><td>+++</td><td>+</td></tr><tr><td> $C_{OUT}$ </td><td>No effect</td><td>+</td><td>+++</td><td>No effect</td><td>+</td><td>+++</td></tr><tr><td> $V_{IN}-V_{OUT}$ </td><td>+</td><td>+</td><td>+</td><td>+++</td><td>+++</td><td>++</td></tr><tr><td>PCB layout</td><td>++</td><td>++</td><td>+</td><td>+</td><td>+++</td><td>+++</td></tr></table>

(1) The number of +'s indicates the improvement in noise or PSRR performance by increasing the parameter value.

(2) Shaded cells indicate the easiest improvement to noise or PSRR performance.

The noise-reduction capacitor, in conjunction with the noise-reduction resistor, forms a low-pass filter (LPF) that filters out the noise from the reference before being gained up with the error amplifier, thereby minimizing the output voltage noise floor. The LPF is a single-pole filter, and the cutoff frequency can be calculated with Equation 10. The typical value of $\mathsf { R } _ { \mathsf { N R } / \mathsf { S S } }$ is 250 kΩ. The effect of the $\mathbf { C } _ { \mathsf { N R / S S } }$ capacitor increases when $\mathsf { V _ { O U T ( n o m ) } }$ increases because the noise from the reference is gained up when the output voltage increases. For low-noise applications, TI recommends a 10-nF to 10-µF C<sub>NR</sub>/SS.

$$
f _ {\text {cutoff}} = 1 / \left(2 \times \pi \times R _ {N R / S S} \times C _ {N R / S S}\right) \tag {10}
$$

The feed-forward capacitor reduces output voltage noise by filtering out the mid-band frequency noise. The feedforward capacitor can be optimized by placing a pole-zero pair near the edge of the loop bandwidth and pushing out the loop bandwidth, thus improving mid-band PSRR.

A larger $\mathbf { C } _ { \mathsf { O U T } }$ or multiple output capacitors reduces high-frequency output voltage noise and PSRR by reducing the high-frequency output impedance of the power supply.

Additionally, a higher input voltage improves the noise and PSRR because greater headroom is provided for the internal circuits. However, a high power dissipation across the die increases the output noise because of the increase in junction temperature.

Good PCB layout improves the PSRR and noise performance by providing heat sinking at low frequencies and isolating $\mathsf { V _ { O U T } }$ at high frequencies.

Table 8-10 lists the output voltage noise for the 10-Hz to 100-kHz band at a 5-V output for a variety of conditions with an input voltage of 5.5 V and a load current of 3 A. The 5-V output was chosen as a worst-case nominal operation for output voltage noise.

Table 8-10. Output Noise Voltage at a 5-V Output (TPS7A8400A)

| OUTPUT VOLTAGE NOISE (μVRMS) | $C_{NR/SS}$ (nF) | $C_{FF}$ (nF) | $C_{OUT}$ (μF) |
| --- | --- | --- | --- |
| 11.7 | 10 | 10 | 47 \|\| 10 \|\| 10 |
| 7.7 | 100 | 10 | 47 \|\| 10 \|\| 10 |
| 6 | 100 | 100 | 47 \|\| 10 \|\| 10 |
| 7.4 | 100 | 10 | 1000 |
| 5.8 | 100 | 100 | 1000 |

## 8.1.3.3.1 Charge Pump Noise

The device internal charge pump generates a minimal amount of noise, as shown in Figure 8-8.

Using a bias rail minimizes the internal charge-pump noise when the internal voltage is clamped, thereby reducing the overall output noise floor.

The high-frequency components of the output voltage noise density curve are filtered out in most applications by using 10-nF to 100-nF bypass capacitors close to the load. Using a ferrite bead between the LDO output and the load input capacitors forms a pi-filter, further reducing the high-frequency noise contribution.

![](images/page_41_chart_body_17.jpg)

<details>
<summary>spectrogram</summary>

| Frequency (Hz) | Noise \((\mu V/\sqrt{Hz})\) :: VIN = 1.5 V, 4.5 \(\mu VRMS\) | Noise \((\mu V/\sqrt{Hz})\) :: VIN = 1.4 V, VBIAS = 5.0 V, 4.5 \(\mu VRMS\) |
| --- | --- | --- |
| ~480000 | ~0.02 | — |
| ~490000 | — | ~0.01 |
| ~950000 | ~0.06 | — |
| ~980000 | — | ~0.035 |
</details>

Figure 8-8. Charge Pump Noise

## 8.1.3.4 Load Transient Response

The load-step transient response is the output voltage response by the LDO to a step in load current, whereby output voltage regulation is maintained. There are two key transitions during a load transient response: the transition from a light to a heavy load and the transition from a heavy to a light load. The regions shown in Figure 8-9 are broken down in this section and are described in Table 8-11. Regions A, E, and H are where the output voltage is in steady-state.

![](images/page_42_image_body_8.jpg)

<details>
<summary>text_image</summary>

VOUTx
B
F
A
C
D
E
G
H
IOUTx
</details>

Figure 8-9. Load Transient Waveform

Table 8-11. Load Transient Waveform Description

| REGION | DESCRIPTION | COMMENT |
| --- | --- | --- |
| A | Regulation | Regulation |
| B | Output current ramping | Initial voltage dip is a result of the depletion of the output capacitor charge. |
| C | LDO responding to transient | Recovery from the dip results from the LDO increasing its sourcing current, and leads to output voltage regulation. |
| D | Reaching thermal equilibrium | At high load currents the LDO takes some time to heat up. During this time the output voltage changes slightly. |
| E | Regulation | Regulation |
| F | Output current ramping | Initial voltage rise results from the LDO sourcing a large current, and leads to the output capacitor charge to increase. |
| G | LDO responding to transient | Recovery from the rise results from the LDO decreasing its sourcing current in combination with the load discharging the output capacitor. |
| H | Regulation | Regulation |

The transient response peaks $( V _ { \mathsf { O U T ( m a x ) } }$ and $V _ { \mathsf { O U T ( m i n ) } }$ are improved by using more output capacitance; however, doing so slows down the recovery time $( \dot { \mathsf { W } } _ { \mathsf { r i s e } } )$ and $W _ { \mathrm { f a l l } } )$ . Figure 8-10 illustrates these parameters during a load transient, with a given pulse duration (PW) and current levels (I<sub>OUT</sub>(LO) and $\mathsf { I } _ { \mathsf { O U T } ( \mathsf { H I } ) } )$

![](images/page_43_chart_body_6.jpg)

<details>
<summary>line</summary>

| Parameter | Description |
| --- | --- |
| VOUT(max) | Maximum output voltage level |
| W_rise | Rise time duration |
| W_fall | Fall time duration |
| I_OUT(HI) | High-level output current waveform |
| PW | Peak width of the pulse |
| t_rise | Rise time duration |
| t_fall | Fall time duration |
| I_OUT(LO) | Low-level output current waveform |
</details>

Figure 8-10. Simplified Load Transient Waveform

## 8.1.4 DC Performance

## 8.1.4.1 Output Voltage Accuracy (V<sub>OUT</sub>)

The device features an output voltage accuracy of 0.75% maximum, with BIAS, that includes the errors introduced by the internal reference, load regulation, line regulation, and operating temperature as specified by the Electrical Characteristics tables in the Specifications section. Output voltage accuracy specifies minimum and maximum output voltage error, relative to the expected nominal output voltage stated as a percent.

## 8.1.4.2 Dropout Voltage (V<sub>DO</sub>)

Generally speaking, the dropout voltage often refers to the minimum voltage difference between the input and output voltage $( V _ { \mathrm { D O } } = V _ { \mathrm { I N } } - V _ { \mathrm { O U T } } )$ that is required for regulation. When $\nabla _ { \mathbb { M } }$ drops below the required $\mathsf { V } _ { \mathsf { D O } }$ for the given load current, the device functions as a resistive switch and does not regulate output voltage. Dropout voltage is proportional to the output current because the device is operating as a resistive switch, as shown in Figure 8-11.

![](images/page_43_chart_body_13.jpg)

<details>
<summary>line</summary>

| IOUT | VDO |
| --- | --- |
| 0 | 0 |
| ~1.5 | ~1.5 |
</details>

Figure 8-11. Dropout Voltage versus Output Current

Dropout voltage is affected by the drive strength for the gate of the pass element, which is nonlinear with respect to $\nabla _ { \mathbb { M } }$ on this device because of the internal charge pump. Dropout voltage increases exponentially when the input voltage nears its maximum operating voltage because the charge pump multiplies the input voltage by a factor of 4 and then is internally clamped to 8 V.

## 8.1.4.2.1 Behavior When Transitioning From Dropout Into Regulation

Some applications can have transients that place the LDO into dropout, such as slower ramps on $\nabla _ { \mathbb { M } }$ for start-up or load transients. As with many other LDOs, the output can overshoot on recovery from these conditions.

A ramping input supply can cause an LDO to overshoot on start-up when the slew rate and voltage levels are in the right range, as shown in Figure 8-12. This condition is easily avoided through either the use of an enable signal, or by increasing the soft-start time with $\mathsf { C _ { S S / N R } } .$

![](images/page_44_chart_body_7.jpg)

<details>
<summary>line</summary>

| Time Phase | Input Voltage | Output Voltage |
| --- | --- | --- |
| Dropout phase | VOUT = VIN - VDO | — |
| Response time (LDO) | VOUT + VDO | — |
| Load current discharge | — | VIN = VOUT(nom) + VDO |
</details>

Figure 8-12. Start-Up Into Dropout

## 8.1.5 Sequencing Requirements

There is no sequencing requirement between the BIAS, IN, and EN pins in the TPS7A84A.

## 8.1.6 Negatively Biased Output

The TPS7A84A output can be negatively biased to the absolute maximum rating, without affecting start-up condition.

## 8.1.7 Reverse Current Protection

As with most LDOs, this device can be damaged by excessive reverse current.

Reverse current is current that flows through the body diode on the pass element instead of the normal conducting channel. This current flow, at high enough magnitudes, degrades long-term reliability of the device resulting from risks of electromigration and excess heat being dissipated across the device. If the current flow gets high enough, a latch-up condition can be entered.

Conditions where excessive reverse current can occur are outlined in this section, all of which can exceed the absolute maximum rating of $V _ { \mathrm { O U T } } > V _ { \mathrm { I N } } + 0 . 3 V$

• If the device has a large $\mathbf { C } _ { \mathsf { O U T } }$ and the input supply collapses quickly with little or no load current,
• The output is biased when the input supply is not established, or
• The output is biased above the input supply.

If excessive reverse current flow is expected in the application, then external protection must be used to protect the device. Figure 8-13 illustrates one approach of protecting the device.

![](images/page_45_image_body_6.jpg)

<details>
<summary>text_image</summary>

Schottky Diode
Internal Body Diode
OUT
CIN
TI Device
COUT
GND
</details>

Figure 8-13. Example Circuit for Reverse Current Protection Using a Schottky Diode

## 8.1.8 Power Dissipation (P<sub>D</sub>)

Circuit reliability demands that proper consideration is given to device power dissipation, location of the circuit on the printed circuit board (PCB), and correct sizing of the thermal plane. The PCB area around the regulator must be as free as possible of other heat-generating devices that cause added thermal stresses.

As a first-order approximation, power dissipation in the regulator depends on the input-to-output voltage difference and load conditions. $\mathsf { P _ { D } }$ can be approximated using Equation 11:

$$
P _ {D} = (V _ {I N} - V _ {O U T}) \times I _ {O U T} \tag {11}
$$

An important note is that power dissipation can be minimized, and thus greater efficiency achieved, by proper selection of the system voltage rails. Proper selection allows the minimum input-to-output voltage differential to be obtained. The low dropout of the device allows for maximum efficiency across a wide range of output voltages.

The main heat conduction path for the device is through the thermal pad on the package. As such, the thermal pad must be soldered to a copper pad area under the device. This pad area contains an array of plated vias that conduct heat to any inner plane areas or to a bottom-side copper plane.

The maximum power dissipation determines the maximum allowable junction temperature $( \mathsf { T } _ { \mathsf { J } } )$ for the device. Power dissipation and junction temperature are most often related by the junction-to-ambient thermal resistance $( \mathsf { R } _ { \theta , \mathsf { J } , \mathsf { A } } )$ of the combined PCB, device package, and the temperature of the ambient air $( \mathsf { T } _ { \mathsf { A } } )$ , according to Equation 12. The equation is rearranged for output current in Equation 13.

$$
T _ {J} = T _ {A} + R _ {\theta J A} \times P _ {D} \tag {12}
$$

$$
\mathrm{I} _ {\text {OUT}} = \left(\mathrm{T} _ {\mathrm{J}} - \mathrm{T} _ {\mathrm{A}}\right) / \left[ \mathrm{R} _ {\theta \mathrm{JA}} \times \left(\mathrm{V} _ {\mathrm{IN}} - \mathrm{V} _ {\mathrm{OUT}}\right) \right] \tag {13}
$$

Unfortunately, this thermal resistance $( \theta , \int A )$ is highly dependent on the heat-spreading capability built into the particular PCB design, and therefore varies according to the total copper area, copper weight, and location of the planes. The $\mathsf { R } _ { \mathsf { \theta } , \mathsf { J } , \mathsf { A } }$ recorded in the Thermal Information table in the Specifications section is determined by the JEDEC standard, PCB, and copper-spreading area, and is only used as a relative measure of package thermal performance. For a well-designed thermal layout, $\mathsf { R } _ { \mathsf { \theta } , \mathsf { J } , \mathsf { A } }$ is actually the sum of the VQFN package junction-to-case (bottom) thermal resistance $( \mathsf { R } _ { \mathsf { \theta } , \mathsf { J C b o t } } )$ plus the thermal resistance contribution by the PCB copper.

## 8.1.8.1 Estimating Junction Temperature

The JEDEC standard now recommends the use of psi (Ψ) thermal metrics to estimate the junction temperatures of the LDO when in-circuit on a typical PCB board application. These metrics are not strictly speaking thermal resistances, but rather offer practical and relative means of estimating junction temperatures. These psi metrics are determined to be significantly independent of the copper-spreading area. The key thermal metrics $( \Psi _ { \mathsf { J T } }$ and $\Psi _ { \mathsf { J B } } )$ are given in the Thermal Information table in the Specifications section and are used in accordance with Equation 14.

$$
\begin{array}{l} \Psi_ {\mathrm{JT}}: T _ {\mathrm{J}} = T _ {\mathrm{T}} + \Psi_ {\mathrm{JT}} \times P _ {\mathrm{D}} \\ \Psi_ {\mathrm{JB}}: T _ {\mathrm{J}} = T _ {\mathrm{B}} + \Psi_ {\mathrm{JB}} \times P _ {\mathrm{D}} \tag {14} \\ \end{array}
$$

where:

$\mathsf { P _ { D } }$ is the power dissipated as explained in Equation 11
$\mathsf { T } _ { \mathsf { T } }$ is the temperature at the center-top of the device package, and
$\mathsf { T _ { B } }$ is the PCB surface temperature measured 1 mm from the device package and centered on the package edge

## 8.1.8.2 Recommended Area for Continuous Operation (RACO)

The operational area of an LDO is limited by the dropout voltage, output current, junction temperature, and input voltage. The recommended area for continuous operation for a linear regulator can be separated into the following parts, shown in Figure 8-14:

• Limited by dropout: Dropout voltage limits the minimum differential voltage between the input and the output $( V _ { 1 \mathrm { N } } - V _ { 0 \mathrm { U T } } )$ at a given output current level; see the Dropout Voltage $( V _ { D O } )$ section for more details.
Limited by rated output current: The rated output current limits the maximum recommended output current level. Exceeding this rating causes the device to fall out of specification.
Limited by thermals: The shape of the slope is given by Equation 13. The slope is nonlinear because the junction temperature of the LDO is controlled by the power dissipation across the LDO; therefore, when $\mathsf { V _ { I N } } -$ $\mathsf { V _ { O U T } }$ increases, the output current must decrease in order to ensure that the rated junction temperature of the device is not exceeded. Exceeding this rating can cause the device to fall out of specifications and reduces long-term reliability.
• Limited by $\nabla _ { \mathbb { M } }$ range: The rated input voltage range governs both the minimum and maximum of $V _ { 1 \mathrm { N } } - V _ { 0 \mathrm { U T } }$

![](images/page_46_chart_body_19.jpg)

<details>
<summary>area</summary>

| Region | Description |
| --- | --- |
| Top | Output Current Limited by Dropout |
| Middle | Rated Output Current |
| Bottom | Output Current Limited by Thermals |
| Left Boundary | Limited by Minimum VIN |
| Right Boundary | Limited by Maximum VIN |
</details>

Figure 8-14. Continuous Operation Slope Region Description

Figure 8-15 to Figure 8-20 show the recommended area of operation curves for this device on a JEDEC-standard, high-K board with a $R_{\Theta \mathrm{MA}}=43.4^{\circ} \mathrm{C} / \mathrm{W}$ , as given in the Thermal Information table in the Specifications section.

![](images/page_47_chart_body_7.jpg)

<details>
<summary>area</summary>

| VIN - VOUT (V) | \(TA = +40{}^{\circ}C (A)\) | \(TA = +55{}^{\circ}C (A)\) | \(TA = +70{}^{\circ}C (A)\) | \(TA = +85{}^{\circ}C (A)\) |
| --- | --- | --- | --- | --- |
| 0.2 | 3 | 3 | 3 | 3 |
| 0.3 | 3 | 3 | 3 | ~2.5 |
| 0.4 | 3 | 3 | ~2.6 | ~2.1 |
| 0.5 | 3 | ~2.8 | ~2.1 | ~1.7 |
| 0.6 | 3 | ~2.4 | ~1.8 | ~1.5 |
| 0.7 | ~2.7 | ~2.1 | ~1.6 | ~1.3 |
| 0.8 | ~2.4 | ~1.9 | ~1.4 | ~1.1 |
| 0.9 | ~2.2 | ~1.7 | ~1.3 | ~1.0 |
| 1.0 | ~2.0 | ~1.6 | ~1.2 | ~0.9 |
| 1.1 | ~1.8 | ~1.5 | ~1.1 | ~0.8 |
| 1.2 | ~1.7 | ~1.4 | ~1.0 | ~0.7 |
| 1.3 | ~1.6 | ~1.3 | ~0.9 | ~0.7 |
| 1.4 | ~1.5 | ~1.2 | ~0.9 | ~0.6 |
| 1.5 | 1.3 | 1.1 | 0.8 | 0.6 |
</details>

Figure 8-15. Recommended Area for Continuous Operation for $\mathrm{V}_{\mathrm{OUT}}=0.9\mathrm{~V}$

![](images/page_47_chart_body_9.jpg)

<details>
<summary>area</summary>

| VIN - VOUT (V) | \(TA = +40{}^{\circ}C (A)\) | \(TA = +55{}^{\circ}C (A)\) | \(TA = +70{}^{\circ}C (A)\) | \(TA = +85{}^{\circ}C (A)\) |
| --- | --- | --- | --- | --- |
| 0.0 | 0 | 0 | 0 | 0 |
| 0.2 | 3 | 3 | 3 | 3 |
| 0.4 | 3 | 3 | ~2.5 | ~2.2 |
| 0.6 | 3 | ~2.5 | ~1.8 | ~1.5 |
| 0.8 | ~2.5 | ~2 | ~1.4 | ~1.1 |
| 1.0 | ~2 | ~1.6 | ~1.1 | ~0.9 |
| 1.2 | ~1.6 | ~1.3 | ~0.9 | ~0.7 |
| 1.4 | ~1.4 | ~1.1 | ~0.8 | ~0.6 |
| 1.5 | 1.3 | 1.1 | 0.8 | 0.6 |
</details>

Figure 8-16. Recommended Area for Continuous Operation for $V _ { \mathrm { O U T } } = 1 . 2 V$

![](images/page_47_chart_body_11.jpg)

<details>
<summary>area</summary>

| VIN - VOUT (V) | \(TA = +40{}^{\circ}C (A)\) | \(TA = +55{}^{\circ}C (A)\) | \(TA = +70{}^{\circ}C (A)\) | \(TA = +85{}^{\circ}C (A)\) |
| --- | --- | --- | --- | --- |
| 0.0 | 0 | 0 | 0 | 0 |
| 0.2 | 3 | 3 | 3 | 3 |
| 0.4 | 3 | 3 | ~2.5 | ~2.2 |
| 0.6 | 3 | ~2.5 | ~1.8 | ~1.4 |
| 0.8 | ~2.4 | ~2.0 | ~1.4 | ~1.1 |
| 1.0 | ~1.9 | ~1.6 | ~1.1 | ~0.9 |
| 1.2 | ~1.6 | ~1.3 | ~0.9 | ~0.7 |
| 1.4 | ~1.4 | ~1.1 | ~0.8 | ~0.6 |
| 1.5 | 1.3 | 1.1 | 0.8 | 0.6 |
</details>

Figure 8-17. Recommended Area for Continuous Operation for $V_{\mathrm{OUT}} = 1.8    V$

![](images/page_47_chart_body_13.jpg)

<details>
<summary>area</summary>

| VIN - VOUT (V) | \(TA = +40{}^{\circ}C (A)\) | \(TA = +55{}^{\circ}C (A)\) | \(TA = +70{}^{\circ}C (A)\) | \(TA = +85{}^{\circ}C (A)\) |
| --- | --- | --- | --- | --- |
| 0.0 | 0 | 0 | 0 | 0 |
| 0.2 | 3 | 3 | 3 | 3 |
| 0.4 | 3 | 3 | ~2.5 | ~2.2 |
| 0.6 | 3 | ~2.5 | ~1.8 | ~1.4 |
| 0.8 | ~2.4 | ~2.0 | ~1.4 | ~1.1 |
| 1.0 | ~2.0 | ~1.6 | ~1.2 | ~0.9 |
| 1.2 | ~1.7 | ~1.3 | ~1.0 | ~0.8 |
| 1.4 | ~1.4 | ~1.1 | ~0.9 | ~0.7 |
| 1.5 | 1.3 | 1.1 | 0.9 | 0.6 |
</details>

Figure 8-18. Recommended Area for Continuous Operation for $V _ { \mathrm { O U T } } = 2 . 5 \mathrm { ~ V ~ }$

![](images/page_47_chart_body_15.jpg)

<details>
<summary>area</summary>

| VIN - VOUT (V) | \(TA = +40{}^{\circ}C (A)\) | \(TA = +55{}^{\circ}C (A)\) | \(TA = +70{}^{\circ}C (A)\) | \(TA = +85{}^{\circ}C (A)\) |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0.3 | 3 | 3 | 3 | 3 |
| 0.6 | 3 | ~2.5 | ~2.1 | ~1.5 |
| 1.0 | ~2.0 | ~1.6 | ~1.3 | ~0.9 |
| 1.5 | ~1.3 | ~1.1 | ~0.9 | ~0.6 |
</details>

Figure 8-19. Recommended Area for Continuous Operation for $\mathrm{V}_{\mathrm{OUT}}=3.3 \mathrm{V}$

![](images/page_47_chart_body_17.jpg)

<details>
<summary>area</summary>

| VIN - VOUT (V) | \(TA = +40{}^{\circ}C (A)\) | \(TA = +55{}^{\circ}C (A)\) | \(TA = +70{}^{\circ}C (A)\) | \(TA = +85{}^{\circ}C (A)\) |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0.35 | 3 | 3 | 3 | ~2.8 |
| 0.65 | 3 | ~2.6 | ~2.1 | ~1.5 |
| 1.5 | 1.3 | 1.1 | 0.9 | 0.6 |
</details>

Figure 8-20. Recommended Area for Continuous Operation for $\mathbf { V _ { O U T } } = 5 \: \mathbf { V }$

## 8.2 Typical Applications

## 8.2.1 Low-Input, Low-Output (LILO) Voltage Conditions

The TPS7A8400A device uses the ANY-OUT configuration to regulate a 3-A load requiring good PSRR at high frequency with low-noise at 0.9 V using a 1.2-V input voltage and a 5-V bias supply. The schematic for this typical application circuit is provided in Figure 8-21.

![](images/page_48_image_body_7.jpg)

<details>
<summary>text_image</summary>

Bias
Supply
CBIAS
1.2 VIN
CIN
CNR/SS
IN
EN
NR/SS
TPS7A8400(01)A
1.6 V (0.8 V)
800 mV(400 mV)
400 mV (200 mV)
200 mV (100 mV)
100 mV (50 mV)
50 mV (25 mV)
GND
BIAS
PG
RPG
OUT
SNS
FB
CFF
TPTSA8400A: 0.9 VOUT
TPS7A8401A: 0.55 VOUT
To Digital Load
ANYOUT
Used to set
voltage
</details>

Figure 8-21. TPS7A84A Typical Application

## 8.2.1.1 Design Requirements

For this design example, use the parameters listed in Table 8-12 as the input parameters.

Table 8-12. TPS7A8400A Design Parameters

| PARAMETER | DESIGN REQUIREMENT |
| --- | --- |
| Input voltage | 1.2 V, ±3%, provided by the dc-dc converter switching at 500 kHz |
| Bias voltage | 5 V, ±5% |
| Output voltage | 0.9 V, ±1% |
| Output current | 3 A (maximum), 100 mA (minimum) |
| RMS noise, 10 Hz to 100 kHz | &lt; 10 μVRMS |
| PSRR at 500 kHz | >40 dB |
| Start-up time | &lt; 25 ms |

## 8.2.1.2 Detailed Design Procedure

At 3 A, the dropout of the TPS7A8400A has 180-mV maximum dropout over temperature, thus a 400-mV headroom is sufficient for operation over both input and output voltage accuracy. The bias rail is provided for better performance for the LILO conditions. The PSRR is greater than 40 dB in these conditions, and noise is less than 10 µV<sub>RMS</sub>, as per Table 8-12.

The ANY-OUT internal resistor network is also used for maximum accuracy.

To achieve 0.9 V on the output, the 100-mV pin is grounded. The voltage value of 100 mV is added to the 0.8-V internal reference voltage for V<sub>OUT</sub>(nom) equal to 0.9 V, as described in Equation 15.

$$
V _ {\text {OUT(nom)}} = V _ {\text {NR / SS}} + 0. 1 \mathrm{V} = 0. 8 \mathrm{V} + 0. 1 \mathrm{V} = 0. 9 \mathrm{V} \tag {15}
$$

Input and output capacitors are selected in accordance with the External Component Selection section. Ceramic capacitances of 47 µF for the input and one $4 7 - \mu F$ capacitor in parallel with two $1 0 - \mu F$ capacitors for the output are selected.

To satisfy the required start-up time and still maintain low-noise performance, a 100-nF $\mathbf { C } _ { \mathsf { N R / S S } }$ is selected. This value is calculated with Equation 16.

$$
t _ {S S} = \left(V _ {N R / S S} \times C _ {N R / S S}\right) / I _ {N R / S S} \tag {16}
$$

At the 3-A maximum load, the internal power dissipation is 0.9 W and corresponds to a $3 9 . 0 6 ^ { \circ } \mathsf { C }$ junction temperature rise for the RGR package on a standard JEDEC board. With an $5 5 ^ { \circ } \mathsf { C }$ maximum ambient temperature, the junction temperature is at 94. $. 0 6 ^ { \circ } \mathbf { C }$ . To further minimize noise, a feed-forward capacitance $( \mathsf { C } _ { \mathsf { F F } } )$ of 10 nF is selected.

## 8.2.1.3 Application Curves

![](images/page_49_chart_body_11.jpg)

<details>
<summary>line</summary>

| Time \((\mu s)\) | IOUT (A) | VOUT, AC (mV) |
| --- | --- | --- |
| 0 | ~0.1 | 0 |
| 10 | ~0.1 | 0 |
| 12 | ~2.8 | ~-45 |
| 15 | ~3.0 | ~-10 |
| 60 | ~3.0 | 0 |
| 61 | ~0.1 | ~45 |
| 70 | ~0.1 | ~15 |
| 80 | ~0.1 | ~-10 |
| 85 | ~0.1 | 0 |
| 100 | ~0.1 | 0 |
</details>

Figure 8-22. Output Load Transient Response

![](images/page_49_chart_body_13.jpg)

<details>
<summary>line</summary>

| Time (ms) | VEN (V) | VOUT, CNR/SS = 0 nF (V) | VOUT, CNR/SS = 10 nF (V) | VOUT, CNR/SS = 47 nF (V) | VOUT, CNR/SS = 100 nF (V) |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 |
| 11 | ~1.1 | ~0.92 | ~0.88 | ~0.88 | ~0.88 |
| 15 | ~1.1 | ~0.92 | ~0.92 | ~0.92 | ~0.92 |
| 20 | ~1.1 | ~0.92 | ~0.92 | ~0.92 | ~0.92 |
| 25 | ~1.1 | ~0.92 | ~0.92 | ~0.92 | ~0.92 |
| 30 | ~1.1 | ~0.92 | ~0.92 | ~0.92 | ~0.92 |
| 35 | ~1.1 | ~0.92 | ~0.92 | ~0.92 | ~0.92 |
| 40 | ~1.1 | ~0.92 | ~0.92 | ~0.92 | ~0.92 |
| 45 | ~1.1 | ~0.92 | ~0.92 | ~0.92 | ~0.92 |
| 50 | ~1.1 | ~0.92 | ~0.92 | ~0.92 | ~0.92 |
</details>

Figure 8-23. Output Start-Up Response

## 9 Power Supply Recommendations

The TPS7A84A device is designed to operate from an input voltage supply range from 1.1 V to 6.5 V. If the input supply is less than 1.4 V, then a bias rail of at least 3 V must be used. The input voltage range provides adequate headroom in order for the device to have a regulated output. This input supply must be well regulated. If the input supply is noisy, additional input capacitors with low ESR may help improve output noise performance.

## 10 Layout

## 10.1 Layout Guidelines

For best overall performance, place all circuit components on the same side of the circuit board and as near as practical to the respective LDO pin connections. Place ground return connections to the input and output capacitor, and to the LDO ground pin as close as possible to each other, connected by a wide, component-side, copper surface. The use of vias and long traces to the input and output capacitors is strongly discouraged and negatively affects system performance. The grounding and layout scheme shown in Figure 10-1 minimizes inductive parasitics, and thereby reduces load-current transients, minimizes noise, and increases circuit stability.

TI also recommends a ground reference plane either embedded in the PCB itself or located on the bottom side of the PCB opposite the components. This reference plane serves to assure accuracy of the output voltage, shield noise, and behaves similarly to a thermal plane to spread (or sink) heat from the LDO device when connected to the thermal pad. In most applications, this ground plane is necessary to meet thermal requirements.

## 10.2 Layout Example

![](images/page_50_image_body_11.jpg)

<details>
<summary>text_image</summary>

Ground Plane for Thermal Relief and Signal Ground
800mV 400mV GND 200mV 100mV
10 9 8 7 6
5 50mV PG
To PG Pullup Supply
To Bias Supply BIAS 12
To Signal Ground NR/SS 13
Enable Signal EN 14
IN 15
16 17 18 OUT OUT
Input Power Plane
GND OUT OUT
Output Power Plane
COUT
CIN
Power Ground Plane
○ Vias used for application purposes.
</details>

Figure 10-1. Example Layout

## 11 Device and Documentation Support

## 11.1 Device Support

## 11.1.1 Development Support

## 11.1.1.1 Evaluation Models

An evaluation module (EVM) is available to assist in the initial circuit performance evaluation using the TPS7A8400A. The summary information for this fixture is shown in Table 11-1.

Table 11-1. Design Kits and Evaluation Models

| NAME | EVALUATION MODEL |
| --- | --- |
| TPS7A8400EVM-753 Evaluation Module | SBVU028 |

The EVM may be requested at the Texas Instruments [web site](https://www.ti.com) through the TPS7A84A product folder.

## 11.1.1.2 Spice Models

Computer simulation of circuit performance using SPICE is often useful when analyzing the performance of analog circuits and systems. A SPICE model for the TPS7A84A device is available through the TPS7A84A product folder under simulation models.

## 11.2 Documentation Support

## 11.2.1 Related Documentation

For related documentation see the following:

Texas Instruments, [High-Accuracy, Overvoltage and Undervoltage Monitor data sheet](https://www.ti.com/lit/pdf/SBVS251)
• Texas Instruments, [TPS7A8400EVM-753 Evaluation Module user guide](https://www.ti.com/lit/pdf/SBVU028)
Texas Instruments, [Pros and Cons of Using a Feed-Forward Capacitor with a Low Dropout Regulator application report](https://www.ti.com/lit/pdf/SBVA042)
• Texas Instruments, [6A Current-Sharing Dual LDO reference guide](https://www.ti.com/lit/pdf/TIDU421)
Texas Instruments, [High-Current Low-Noise Parallel LDO reference design](http://www.ti.com/tool/TIDA-01232)

## 11.3 Receiving Notification of Documentation Updates

To receive notification of documentation updates, navigate to the device product folder on [ti.com](https://www.ti.com). Click on Subscribe to updates to register and receive a weekly digest of any product information that has changed. For change details, review the revision history included in any revised document.

## 11.4 Support Resources

[TI E2E™ support forums](https://e2e.ti.com) are an engineer's go-to source for fast, verified answers and design help — straight from the experts. Search existing answers or ask your own question to get the quick design help you need.

Linked content is provided "AS IS" by the respective contributors. They do not constitute TI specifications and do not necessarily reflect TI's views; see TI's [Terms of Use](https://www.ti.com/corp/docs/legal/termsofuse.shtml).

## 11.5 Trademarks

ANY-OUT™ are trademarks of Texas Instruments.

TI E2E™ is a trademark of Texas Instruments.

All trademarks are the property of their respective owners.

## 11.6 Electrostatic Discharge Caution

![](images/page_51_image_body_35.jpg)

This integrated circuit can be damaged by ESD. Texas Instruments recommends that all integrated circuits be handled with appropriate precautions. Failure to observe proper handling and installation procedures can cause damage.

ESD damage can range from subtle performance degradation to complete device failure. Precision integrated circuits may be more susceptible to damage because very small parametric changes could cause the device not to meet its published specifications.

## 11.7 Glossary

[**TI Glossary**](https://www.ti.com/lit/pdf/SLYZ022) This glossary lists and explains terms, acronyms, and definitions.

## Mechanical, Packaging, and Orderable Information

The following pages include mechanical, packaging, and orderable information. This information is the most current data available for the designated devices. This data is subject to change without notice and revision of this document. For browser-based versions of this data sheet, refer to the left-hand navigation.

PACKAGING INFORMATION

<table><tr><td>Orderable Device</td><td>Status(1)</td><td>Package Type</td><td>Package Drawing</td><td>Pins</td><td>Package Qty</td><td>Eco Plan(2)</td><td>Lead finish/ Ball material(6)</td><td>MSL Peak Temp(3)</td><td>Op Temp (°C)</td><td>Device Marking(4/5)</td><td>Samples</td></tr><tr><td>TPS7A8400ARGRR</td><td>ACTIVE</td><td>VQFN</td><td>RGR</td><td>20</td><td>3000</td><td>RoHS &amp; Green</td><td>NIPDAU</td><td>Level-2-260C-1 YEAR</td><td>-40 to 125</td><td>8400A</td><td rowspan="3"><img src="images/page_53_table_body_7_1.jpg"/></td></tr><tr><td>TPS7A8400ARGRT</td><td>ACTIVE</td><td>VQFN</td><td>RGR</td><td>20</td><td>250</td><td>RoHS &amp; Green</td><td>NIPDAU</td><td>Level-2-260C-1 YEAR</td><td>-40 to 125</td><td>8400A</td></tr><tr><td>TPS7A8401ARGRR</td><td>ACTIVE</td><td>VQFN</td><td>RGR</td><td>20</td><td>3000</td><td>RoHS &amp; Green</td><td>NIPDAU</td><td>Level-2-260C-1 YEAR</td><td>-40 to 125</td><td>8401A</td></tr></table>

(1) The marketing status values are defined as follows:

ACTIVE: Product device recommended for new designs.

LIFEBUY: TI has announced that the device will be discontinued, and a lifetime-buy period is in effect.

NRND: Not recommended for new designs. Device is in production to support existing customers, but TI does not recommend using this part in a new design.

PREVIEW: Device has been announced but is not in production. Samples may or may not be available.

OBSOLETE: TI has discontinued the production of the device.

(2) RoHS: TI defines "RoHS" to mean semiconductor products that are compliant with the current EU RoHS requirements for all 10 RoHS substances, including the requirement that RoHS substance do not exceed 0.1% by weight in homogeneous materials. Where designed to be soldered at high temperatures, "RoHS" products are suitable for use in specified lead-free processes. TI may reference these types of products as "Pb-Free".

RoHS Exempt: TI defines "RoHS Exempt" to mean products that contain lead but are compliant with EU RoHS pursuant to a specific EU RoHS exemption.

Green: TI defines "Green" to mean the content of Chlorine (Cl) and Bromine (Br) based flame retardants meet JS709B low halogen requirements of <=1000ppm threshold. Antimony trioxide based flame retardants must also meet the <=1000ppm threshold requirement.

(3) MSL, Peak Temp. - The Moisture Sensitivity Level rating according to the JEDEC industry standard classifications, and peak solder temperature.

(4) There may be additional marking, which relates to the logo, the lot trace code information, or the environmental category on the device.

(5) Multiple Device Markings will be inside parentheses. Only one Device Marking contained in parentheses and separated by a "\~" will appear on a device. If a line is indented then it is a continuation of the previous line and the two combined represent the entire Device Marking for that device.

(6) Lead finish/Ball material - Orderable Devices may have multiple material finish options. Finish options are separated by a vertical ruled line. Lead finish/Ball material values may wrap to two lines if the finish value exceeds the maximum column width.

**Important Information and Disclaimer:**The information provided on this page represents TI's knowledge and belief as of the date that it is provided. TI bases its knowledge and belief on information provided by third parties, and makes no representation or warranty as to the accuracy of such information. Efforts are underway to better integrate information from third parties. TI has taken and continues to take reasonable steps to provide representative and accurate information but may not have conducted destructive testing or chemical analysis on incoming materials and chemicals. TI and TI suppliers consider certain information to be proprietary, and thus CAS numbers and other limited information may not be available for release.

In no event shall TI's liability arising out of such information exceed the total purchase price of the TI part(s) at issue in this document sold by TI to Customer on an annual basis.

TAPE AND REEL INFORMATION

![](images/page_55_image_body_7.jpg)

<details>
<summary>text_image</summary>

REEL DIMENSIONS
Reel
Diameter
Reel Wid
</details>

TAPE DIMENSIONS

![](images/page_55_image_body_9.jpg)

<details>
<summary>text_image</summary>

K0 ← P1 →
B0
W
Cavity → A0 ←
</details>

| A0 | Dimension designed to accommodate the component width |
| --- | --- |
| B0 | Dimension designed to accommodate the component length |
| K0 | Dimension designed to accommodate the component thickness |
| W | Overall width of the carrier tape |
| P1 | Pitch between successive cavity centers |

QUADRANT ASSIGNMENTS FOR PIN 1 ORIENTATION IN TAPE

![](images/page_55_image_body_12.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["User Direction of Feed"] --> B["Pocket Quadrants"]
  B --> C["Q1 Q2\nQ3 Q4"]
  C --> D["Sprocket Holes"]
```
</details>

\*All dimensions are nominal

| Device | Package Type | Package Drawing | Pins | SPQ | Reel Diameter (mm) | Reel Width W1 (mm) | A0 (mm) | B0 (mm) | K0 (mm) | P1 (mm) | W (mm) | Pin1 Quadrant |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TPS7A8400ARGRR | VQFN | RGR | 20 | 3000 | 330.0 | 12.4 | 3.75 | 3.75 | 1.15 | 8.0 | 12.0 | Q2 |
| TPS7A8400ARGRT | VQFN | RGR | 20 | 250 | 180.0 | 12.4 | 3.75 | 3.75 | 1.15 | 8.0 | 12.0 | Q2 |
| TPS7A8401ARGRR | VQFN | RGR | 20 | 3000 | 330.0 | 12.4 | 3.75 | 3.75 | 1.15 | 8.0 | 12.0 | Q2 |

![](images/page_56_image_body_6.jpg)

<details>
<summary>text_image</summary>

TAPE AND REEL BOX DIMENSIONS
W
L
H
</details>

\*All dimensions are nominal

| Device | Package Type | Package Drawing | Pins | SPQ | Length (mm) | Width (mm) | Height (mm) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TPS7A8400ARGRR | VQFN | RGR | 20 | 3000 | 367.0 | 367.0 | 35.0 |
| TPS7A8400ARGRT | VQFN | RGR | 20 | 250 | 210.0 | 185.0 | 35.0 |
| TPS7A8401ARGRR | VQFN | RGR | 20 | 3000 | 367.0 | 367.0 | 35.0 |

RGR (S-PVQFN-N20)

PLASTIC QUAD FLATPACK NO-LEAD

![](images/page_57_image_body_3.jpg)

Bottom View

4210217/A 04/2009

NOTES: A. All linear dimensions are in millimeters. Dimensioning and tolerancing per ASME Y14.5M-1994.

B. This drawing is subject to change without notice.

C. QFN (Quad Flatpack No-Lead) package configuration.

![](images/page_57_image_body_9.jpg)

The package thermal pad must be soldered to the board for thermal and mechanical performance. See the Product Data Sheet for details regarding the exposed thermal pad dimensions.

![](images/page_57_image_body_11.jpg)

Pin 1 identifiers are located on both top and bottom of the package and within the zone indicated The Pin 1 identifiers are either a molded, marked, or metal feature.

RGR (S-PVQFN-N20)

PLASTIC QUAD FLATPACK NO-LEAD

## THERMAL INFORMATION

This package incorporates an exposed thermal pad that is designed to be attached directly to an external heatsink. The thermal pad must be soldered directly to the printed circuit board (PCB). After soldering, the PCB can be used as a heatsink. In addition, through the use of thermal vias, the thermal pad can be attached directly to the appropriate copper plane shown in the electrical schematic for the device, or alternatively, can be attached to a special heatsink structure designed into the PCB. This design optimizes the heat transfer from the integrated circuit (IC).

For information on the Quad Flatpack No-Lead (QFN) package and its advantages, refer to Application Report, QFN/SON PCB Attachment, Texas Instruments Literature No. SLUA271. This document is available at www.ti.com.

The exposed thermal pad dimensions for this package are shown in the following illustration.

![](images/page_58_image_body_7.jpg)

<details>
<summary>text_image</summary>

PIN 1 INDICATOR
C 0,30
1
5
20
Exposed Thermal Pad
6
2,05±0,10
16
10
15
11
2,05±0,10
</details>

Bottom View

Exposed Thermal Pad Dimensions

4210218/E 04/14

NOTE: All linear dimensions are in millimeters

RGR (S-PVQFN-N20)

PLASTIC QUAD FLATPACK NO-LEAD

![](images/page_59_image_body_3.jpg)

<details>
<summary>text_image</summary>

Example Board Layout
4,30
4,30
2,60
2,05
2,05
16x0,50
20x0,28
Non Solder Mask Defined Pad
R0,14
0,08
0,85
0,28
All Around
Example Solder Mask Opening (Note F)
Example Pad Geometry (Note C)
Example Stencil Design
0.125mm Stencil Thickness (Note E)
4,25
4,25
2,65
0,82 SQ
0,30
0,80 x 20 PL.
16x0,50
0,23 x 20 PL.
64% solder coverage by printed area on center thermal pad
Example Via Layout Design may vary depending on constraints (Note D, F)
1,00
1,00
4xØ0,2
</details>

4210932/D 04/14

NOTES: A. All linear dimensions are in millimeters.

B. This drawing is subject to change without notice.

C. Publication IPC-7351 is recommended for alternate designs.

D. This package is designed to be soldered to a thermal pad on the board. Refer to Application Note, Quad Flat-Pack QFN/SON PCB Attachment, Texas Instruments Literature No. SLUA271, and also the Product Data Sheets for specific thermal information, via requirements, and recommended board layout. These documents are available at www.ti.com &lt;http://www.ti.com&gt;.

E. Laser cutting apertures with trapezoidal walls and also rounding corners will offer better paste release. Customers should contact their board assembly site for stencil design recommendations. Refer to IPC 7525 for stencil design considerations.

F. Customers should contact their board fabrication site for minimum solder mask web tolerances between signal pads.

## IMPORTANT NOTICE AND DISCLAIMER

TI PROVIDES TECHNICAL AND RELIABILITY DATA (INCLUDING DATASHEETS), DESIGN RESOURCES (INCLUDING REFERENCE DESIGNS), APPLICATION OR OTHER DESIGN ADVICE, WEB TOOLS, SAFETY INFORMATION, AND OTHER RESOURCES “AS IS” AND WITH ALL FAULTS, AND DISCLAIMS ALL WARRANTIES, EXPRESS AND IMPLIED, INCLUDING WITHOUT LIMITATION ANY IMPLIED WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE OR NON-INFRINGEMENT OF THIRD PARTY INTELLECTUAL PROPERTY RIGHTS.

These resources are intended for skilled developers designing with TI products. You are solely responsible for (1) selecting the appropriate TI products for your application, (2) designing, validating and testing your application, and (3) ensuring your application meets applicable standards, and any other safety, security, or other requirements. These resources are subject to change without notice. TI grants you permission to use these resources only for development of an application that uses the TI products described in the resource. Other reproduction and display of these resources is prohibited. No license is granted to any other TI intellectual property right or to any third party intellectual property right. TI disclaims responsibility for, and you will fully indemnify TI and its representatives against, any claims, damages, costs, losses, and liabilities arising out of your use of these resources.

TI’s products are provided subject to TI’s Terms of Sale ([www.ti.com/legal/termsofsale.html](http://www.ti.com/legal/termsofsale.html)) or other applicable terms available either on [ti.com](http://www.ti.com) or provided in conjunction with such TI products. TI’s provision of these resources does not expand or otherwise alter TI’s applicable warranties or warranty disclaimers for TI products.

Mailing Address: Texas Instruments, Post Office Box 655303, Dallas, Texas 75265

Copyright © 2020, Texas Instruments Incorporated