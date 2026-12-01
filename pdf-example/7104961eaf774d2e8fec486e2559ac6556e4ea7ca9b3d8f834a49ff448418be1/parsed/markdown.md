## 1. General description

The PCA9548A is an octal bidirectional translating switch controlled via the I<sup>2</sup>C-bus. The SCL/SDA upstream pair fans out to eight downstream pairs, or channels. Any individual SCx/SDx channel or combination of channels can be selected, determined by the contents of the programmable control register.

An active LOW reset input allows the PCA9548A to recover fro<u>m a situ</u>ation where one of the downstream I<sup>2</sup>C-buses is stuck in a LOW state. Pulling the RESET pin LOW resets the I<sup>2</sup>C-bus state machine and causes all the channels to be deselected as does the internal Power-on reset function.

The pass gates of the switches are constructed such that the V<sub>DD</sub> pin can be used to limit the maximum high voltage which will be passed by the PCA9548A. This allows the use of different bus voltages on each pair, so that 1.8 V or 2.5 V or 3.3 V parts can communicate with 5 V parts without any additional protection. External pull-up resistors pull the bus up to the desired voltage level for each channel. All I/O pins are 6 V tolerant.

## 2. Features and benefits

 1-of-8 bidirectional translating switches
 I<sup>2</sup>C-bus interface logic; compatible with SMBus standards
 Active LOW reset input
 Three address pins allowing up to eight devices on the I<sup>2</sup>C-bus
 Channel selection via $1 2 \mathbb { C } \cdot$ -bus, in any combination
 Power-up with all switch channels deselected
 Low $\mathsf { R _ { o n } }$ switches
 Allows voltage level translation between 1.8 V, 2.5 V, 3.3 V and 5 V buses
 No glitch on power-up
 Supports hot insertion
 Low standby current
 Operating power supply voltage range of 2.3 V to 5.5 V
 6 V tolerant inputs
 0 Hz to 400 kHz clock frequency
 ESD protection exceeds 2000 V HBM per JESD22-A114 and 1000 V CDM per JESD22-C101
 Latch-up testing is done to JEDEC Standard JESD78 which exceeds 100 mA
 Three packages offered: SO24, TSSOP24, and HVQFN24

## 3. Ordering information

Table 1. Ordering information

<table><tr><td rowspan="2">Type number</td><td rowspan="2">Topside marking</td><td colspan="3">Package</td></tr><tr><td>Name</td><td>Description</td><td>Version</td></tr><tr><td>PCA9548ABS</td><td>548A</td><td>HVQFN24</td><td>plastic thermal enhanced very thin quad flat package; no leads; 24 terminals; body  $4 \times 4 \times 0.85$  mm</td><td>SOT616-1</td></tr><tr><td>PCA9548AD</td><td>PCA9548AD</td><td>SO24</td><td>plastic small outline package; 24 leads; body width 7.5 mm</td><td>SOT137-1</td></tr><tr><td>PCA9548APW</td><td>PCA9548A</td><td>TSSOP24</td><td>plastic thin shrink small outline package; 24 leads; body width 4.4 mm</td><td>SOT355-1</td></tr></table>

## 3.1 Ordering options

Table 2. Ordering options

<table><tr><td>Type number</td><td>Orderable part number</td><td>Package</td><td>Packing method</td><td>Minimum order quantity</td><td>Temperature</td></tr><tr><td rowspan="2">PCA9548ABS</td><td>PCA9548ABS,118</td><td>HVQFN24</td><td>Reel pack, SMD, 13-inch</td><td>6000</td><td> $T_{amb}$ = -40 °C to +85 °C</td></tr><tr><td>PCA9548ABSHP</td><td>HVQFN24</td><td>Reel pack, SMD, 13-inch, turned</td><td>6000</td><td> $T_{amb}$ = -40 °C to +85 °C</td></tr><tr><td rowspan="2">PCA9548AD</td><td>PCA9548AD,112</td><td>SO24</td><td>Tube, bulk pack</td><td>1200</td><td> $T_{amb}$ = -40 °C to +85 °C</td></tr><tr><td>PCA9548AD,118</td><td>SO24</td><td>Reel pack, SMD, 13-inch</td><td>1000</td><td> $T_{amb}$ = -40 °C to +85 °C</td></tr><tr><td rowspan="2">PCA9548APW</td><td>PCA9548APW,112</td><td>TSSOP24</td><td>Tube, bulk pack</td><td>1575</td><td> $T_{amb}$ = -40 °C to +85 °C</td></tr><tr><td>PCA9548APW,118</td><td>TSSOP24</td><td>Reel pack, SMD, 13-inch</td><td>2500</td><td> $T_{amb}$ = -40 °C to +85 °C</td></tr></table>

## 4. Block diagram

![](images/page_2_image_body_4.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph TD
  SC0["SC0"] -->|"RESET"| VSS["Vss"]
  VSS -->|"RESET CIRCUIT"| RESET["RESET CIRCUIT"]
  RESET -->|"RESET"| SCL["SCL"]
  SCL -->|"RESET"| SDA["SDA"]
  SDA -->|"RESET"| INPUTFilter["INPUT FILTER"]
  INPUTFilter -->|"RESET"| I²C_BUS["I²C-BUS CONTROL"]
  ICBus["I²C_BUS"] -->|"RESET"| SwitchLogic["SWITCH CONTROL LOGIC"]
  SwitchLogic -->|"RESET"| RESET
  RESET -->|"RESET"| VSS
  VSS -->|"RESET"| VSS
  VSS -->|"RESET"| RESET
  RESET -->|"RESET"| ICBus
  ICBus -->|"RESET"| A0["A0"]
  ICBus -->|"RESET"| A1["A1"]
  ICBus -->|"RESET"| A2["A2"]
```
</details>

Fig 1. Block diagram of PCA9548A

## 5. Pinning information

## 5.1 Pinning

![](images/page_3_image_body_5.jpg)

<details>
<summary>text_image</summary>

A0 1
A1 2
RESET 3
SD0 4
SC0 5
SD1 6
SC1 7
SD2 8
SC2 9
SD3 10
SC3 11
Vss 12
PCA9548AD
24 VDD
23 SDA
22 SCL
21 A2
20 SC7
19 SD7
18 SC6
17 SD6
16 SC5
15 SD5
14 SC4
13 SD4
002aab199
</details>

Fig 2. Pin configuration for SO24

![](images/page_3_image_body_7.jpg)

<details>
<summary>text_image</summary>

A0 1
A1 2
RESET 3
SD0 4
SC0 5
SD1 6
SC1 7
SD2 8
SC2 9
SD3 10
SC3 11
Vss 12
PCA9548APW
24 VDD
23 SDA
22 SCL
21 A2
20 SC7
19 SD7
18 SC6
17 SD6
16 SC5
15 SD5
14 SC4
13 SD4
002aab200
</details>

Fig 3. Pin configuration for TSSOP24

![](images/page_3_image_body_9.jpg)

<details>
<summary>text_image</summary>

terminal 1
index area
RESET
A1 A0 VDD SDA SCL
24 23 22 21 20 19
SD0 1
SC0 2
SD1 3
SC1 4
SD2 5
SC2 6
PCA9548ABS
18 A2
17 SC7
16 SD7
15 SC6
14 SD6
13 SC5
7 8 9 10 11 12
SD3 SC3 Vss SD4 SC4 SD5
Transparent top view
002aab201
</details>

Fig 4. Pin configuration for HVQFN24 (transparent top view)

## 5.2 Pin description

Table 3. Pin description

<table><tr><td rowspan="2">Symbol</td><td colspan="2">Pin</td><td rowspan="2">Description</td></tr><tr><td>SO24, TSSOP24</td><td>HVQFN24</td></tr><tr><td>A0</td><td>1</td><td>22</td><td>address input 0</td></tr><tr><td>A1</td><td>2</td><td>23</td><td>address input 1</td></tr><tr><td>RESET</td><td>3</td><td>24</td><td>active LOW reset input</td></tr><tr><td>SD0</td><td>4</td><td>1</td><td>serial data 0</td></tr><tr><td>SC0</td><td>5</td><td>2</td><td>serial clock 0</td></tr><tr><td>SD1</td><td>6</td><td>3</td><td>serial data 1</td></tr><tr><td>SC1</td><td>7</td><td>4</td><td>serial clock 1</td></tr><tr><td>SD2</td><td>8</td><td>5</td><td>serial data 2</td></tr><tr><td>SC2</td><td>9</td><td>6</td><td>serial clock 2</td></tr><tr><td>SD3</td><td>10</td><td>7</td><td>serial data 3</td></tr><tr><td>SC3</td><td>11</td><td>8</td><td>serial clock 3</td></tr><tr><td> $V_{ss}$ </td><td>12</td><td>9[1]</td><td>supply ground</td></tr><tr><td>SD4</td><td>13</td><td>10</td><td>serial data 4</td></tr><tr><td>SC4</td><td>14</td><td>11</td><td>serial clock 4</td></tr><tr><td>SD5</td><td>15</td><td>12</td><td>serial data 5</td></tr><tr><td>SC5</td><td>16</td><td>13</td><td>serial clock 5</td></tr><tr><td>SD6</td><td>17</td><td>14</td><td>serial data 6</td></tr><tr><td>SC6</td><td>18</td><td>15</td><td>serial clock 6</td></tr><tr><td>SD7</td><td>19</td><td>16</td><td>serial data 7</td></tr><tr><td>SC7</td><td>20</td><td>17</td><td>serial clock 7</td></tr><tr><td>A2</td><td>21</td><td>18</td><td>address input 2</td></tr><tr><td>SCL</td><td>22</td><td>19</td><td>serial clock line</td></tr><tr><td>SDA</td><td>23</td><td>20</td><td>serial data line</td></tr><tr><td> $V_{DD}$ </td><td>24</td><td>21</td><td>supply voltage</td></tr></table>

[1] HVQFN24 package die supply ground is connected to both the V<sub>SS</sub> pin and the exposed center pad. The V<sub>SS</sub> pin must be connected to supply ground for proper device operation. For enhanced thermal, electrical, and board-level performance, the exposed pad needs to be soldered to the board using a corresponding thermal pad on the board, and for proper heat conduction through the board thermal vias need to be incorporated in the PCB in the thermal pad region.

## 6. Functional description

Refer to <u>Figure 1 “Block diagram of PCA9548A”</u>.

## 6.1 Device address

Following a START condition, the bus master must output the address of the slave it is accessing. The address of the PCA9548A is shown in <u>Figure 5</u>. To conserve power, no internal pull-up resistors are incorporated on the hardware selectable address pins and they must be pulled HIGH or LOW.

![](images/page_5_image_body_7.jpg)

<details>
<summary>text_image</summary>

1 1 1 0 A2 A1 A0 R/W
fixed hardware
selectable
002aab189
</details>

Fig 5. Slave address

The last bit of the slave address defines the operation to be performed. When set to logic 1 a read is selected, while a logic 0 selects a write operation.

## 6.2 Control register

Following the successful acknowledgement of the slave address, the bus master will send a byte to the PCA9548A, which will be stored in the control register. If multiple bytes are received by the PCA9548A, it will save the last byte received. This register can be written and read via the I<sup>2</sup>C-bus.

![](images/page_5_image_body_12.jpg)

<details>
<summary>text_image</summary>

channel selection bits
(read/write)
7 6 5 4 3 2 1 0
B7 B6 B5 B4 B3 B2 B1 B0
channel 0
channel 1
channel 2
channel 3
channel 4
channel 5
channel 6
channel 7
002aab204
</details>

Fig 6. Control register

## 6.2.1 Control register definition

One or several SCx/SDx downstream pair, or channel, is selected by the contents of the control register. This register is written after the PCA9548A has been addressed. The 2 LSBs of the control byte are used to determine which channel is to be selected. When a channel is selected, the channel will become active after a STOP condition has been placed on the I<sup>2</sup>C-bus. This ensures that all SCx/SDx lines will be in a HIGH state when the channel is made active, so that no false conditions are generated at the time of connection.

Table 4. Control register: Write—channel selection; Read—channel status

<table><tr><td>B7</td><td>B6</td><td>B5</td><td>B4</td><td>B3</td><td>B2</td><td>B1</td><td>B0</td><td>Command</td></tr><tr><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td>0</td><td>channel 0 disabled</td></tr><tr><td>1</td><td>channel 0 enabled</td></tr><tr><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">0/1</td><td rowspan="2">X</td><td>channel 1 disabled</td></tr><tr><td>channel 1 enabled</td></tr><tr><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">0/1</td><td rowspan="2">X</td><td rowspan="2">X</td><td>channel 2 disabled</td></tr><tr><td>channel 2 enabled</td></tr><tr><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">0/1</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td>channel 3 disabled</td></tr><tr><td>channel 3 enabled</td></tr><tr><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">0/1</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td>channel 4 disabled</td></tr><tr><td>channel 4 enabled</td></tr><tr><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">0/1</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td>channel 5 disabled</td></tr><tr><td>channel 5 enabled</td></tr><tr><td rowspan="2">X</td><td rowspan="2">0/1</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td>channel 6 disabled</td></tr><tr><td>channel 6 enabled</td></tr><tr><td rowspan="2">0/1</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td rowspan="2">X</td><td>channel 7 disabled</td></tr><tr><td>channel 7 enabled</td></tr></table>

**Remark:** Multiple channels can be enabled at the same time. Example: $\mathsf{B}7 = 0,   \mathsf{B}6 = 1$ B5 = 0, B4 = 0, B3 = 1, B2 = 1, B1 = 0, B0 = 0, means that channels 7, 5, 4, 1 and 0 are disabled and channels $6 , 3 ,$ and 2 are enabled. Care should be taken not to exceed the maximum bus capacitance. Default condition is all zeroes.

## 6.3 RESET input

The RESET input is an active LOW signal which may be used to recover from a bus fault condition. By asserting this signal LOW for a minimum of $t _ { w ( r s t ) L }$ , the PCA<u>9548A w</u>ill reset its register and I<sup>2</sup>C-bus state machine and will deselect all channels. The RESET input must be connected to $\nabla _ { \mathrm { D D } }$ through a pull-up resistor.

## 6.4 Power-on reset

When power is applied to $\mathsf { V _ { D D } } ,$ an internal Power-On Reset (POR) holds the PCA9548A in a reset condition until $\mathsf { V _ { D D } }$ has reached $\mathsf { V _ { P O R } }$ . At this point, the reset condition is released and the PCA9548A register and I<sup>2</sup>C-bus state machine are initialized to their default states (all zeroes) causing all the channels to be deselected. Thereafter, $\nabla _ { \mathrm { D D } }$ must be lowered below 0.2 V to reset the device.

## 6.5 Voltage translation

The pass gate transistors of the PCA9548A are constructed such that the $\mathsf { V _ { D D } }$ voltage can be used to limit the maximum voltage that will be passed from one $1 2 \mathbb { C } .$ -bus to another.

![](images/page_7_chart_body_5.jpg)

<details>
<summary>line</summary>

| VDD (V) | (1) Vo(sw) (V) | (2) Vo(sw) (V) | (3) Vo(sw) (V) |
| --- | --- | --- | --- |
| 2.0 | ~1.4 | ~1.1 | — |
| 2.5 | ~1.8 | ~1.5 | ~1.2 |
| 3.0 | ~2.2 | ~1.9 | ~1.6 |
| 3.5 | ~2.6 | ~2.3 | ~2.0 |
| 4.0 | ~3.0 | ~2.7 | ~2.4 |
| 4.5 | ~3.4 | ~3.1 | ~2.8 |
| 5.0 | ~3.8 | ~3.5 | ~3.2 |
| 5.5 | ~4.2 | ~3.9 | ~3.6 |
</details>

(1) maximum

(2) typical

(3) minimum

Fig 7. Pass gate voltage versus supply voltage

Figure 7 shows the voltage characteristics of the pass gate transistors (note that the PCA9548A is only tested at the points specified in Section 11 “Static characteristics” of this data sheet). In order for the PCA9548A to act as a voltage translator, the $\mathsf { V } _ { \mathsf { o } ( \mathsf { s w } ) }$ voltage should be equal to, or lower than the lowest bus voltage. For example, if the main bus was running at 5 V, and the downstream buses were 3.3 V and 2.7 V, then $\mathsf { V _ { o ( s w ) } }$ should be equal to or below 2.7 V to effectively clamp the downstream bus voltages. Looking at Figure 7, we see that $V _ { 0 ( \mathrm { S W } ) ( \mathrm { m a x } ) }$ will be at 2.7 V when the PCA9548A supply voltage is 3.5 V or lower, so the PCA9548A supply voltage could be set to 3.3 V. Pull-up resistors can then be used to bring the bus voltages to their appropriate levels (see Figure 14).

More Information can be found in Application Note AN262: PCA954X family of I<sup>2</sup>C/SMBus multiplexers and switches.

## 7. Characteristics of the I<sup>2</sup>C-bus

The I<sup>2</sup>C-bus is for 2-way, 2-line communication between different ICs or modules. The two lines are a serial data line (SDA) and a serial clock line (SCL). Both lines must be connected to a positive supply via a pull-up resistor when connected to the output stages of a device. Data transfer may be initiated only when the bus is not busy.

## 7.1 Bit transfer

One data bit is transferred during each clock pulse. The data on the SDA line must remain stable during the HIGH period of the clock pulse as changes in the data line at this time will be interpreted as control signals (see <u>Figure 8</u>).

![](images/page_8_image_body_7.jpg)

<details>
<summary>text_image</summary>

SDA
SCL
data line
stable;
data valid
change of data
allowed
mba607
</details>

Fig 8. Bit transfer

## 7.2 START and STOP conditions

Both data and clock lines remain HIGH when the bus is not busy. A HIGH-to-LOW transition of the data line while the clock is HIGH is defined as the START condition (S). A LOW-to-HIGH transition of the data line while the clock is HIGH is defined as the STOP condition (P) (see <u>Figure 9</u>).

![](images/page_8_image_body_11.jpg)

<details>
<summary>text_image</summary>

SDA
SCL
START condition
P
STOP condition
mba608
</details>

Fig 9. Definition of START and STOP conditions

## 7.3 System configuration

A device generating a message is a ‘transmitter’, a device receiving is the ‘receiver’. The device that controls the message is the ‘master’ and the devices which are controlled by the master are the ‘slaves’ (see <u>Figure 10</u>).

![](images/page_9_image_body_3.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  SDA["SDA"] --> MASTER_TRANSMITTER/RECEIVER["MASTER TRANSMITTER/RECEIVER"]
  SCL["SCL"] --> SLAVE["SLAVE RECEIVER"]
  SDA --> SLAVE_TRANSMITTER/RECEIVER["SLAVE TRANSMITTER/RECEIVER"]
  SDA --> MASTER_TRANSMITTER["MASTER TRANSMITTER"]
  SDA --> MASTER_TRANSMITTER/RECEIVER["MASTER TRANSMITTER/RECEIVER"]
  SDA --> I2C_BUS_Multiplexer["I2C-BUS MULTIPLEXER"]
  SLAVE --> Slave["SLAVE"]
  Slave --> ...["..."]
  node["..."] --> I2CBusMultiplexer["I2C_BUS Multiplexer"]
```
</details>

Fig 10. System configuration

## 7.4 Acknowledge

The number of data bytes transferred between the START and the STOP conditions from transmitter to receiver is not limited. Each byte of eight bits is followed by one acknowledge bit. The acknowledge bit is a HIGH level put on the bus by the transmitter, whereas the master generates an extra acknowledge related clock pulse.

A slave receiver which is addressed must generate an acknowledge after the reception of each byte. Also, a master must generate an acknowledge after the reception of each byte that has been clocked out of the slave transmitter. The device that acknowledges has to pull down the SDA line during the acknowledge clock pulse so that the SDA line is stable LOW during the HIGH period of the acknowledge related clock pulse; set-up and hold times must be taken into account.

A master receiver must signal an end of data to the transmitter by not generating an acknowledge on the last byte that has been clocked out of the slave. In this event, the transmitter must leave the data line HIGH to enable the master to generate a STOP condition.

![](images/page_9_image_body_9.jpg)

<details>
<summary>text_image</summary>

data output
by transmitter
data output
by receiver
SCL from master
START condition
S
1
2
8
9
not acknowledge
acknowledge
clock pulse for
acknowledgement
002aaa987
</details>

Fig 11. Acknowledgement on the I<sup>2</sup>C-bus

## 7.5 Bus transactions

Data is transmitted to the PCA9548A control register using the Write mode as shown in <u>Figure 12</u>.

![](images/page_10_image_body_5.jpg)

<details>
<summary>text_image</summary>

SDA
START condition
slave address
R/W
acknowledge from slave
control register
acknowledge from slave
STOP condition
002aab205
</details>

Fig 12. Write control register

Data is read from PCA9548A using the Read mode as shown in <u>Figure 13</u>.

![](images/page_10_image_body_8.jpg)

<details>
<summary>text_image</summary>

SDA
slave address
START condition
R/W
acknowledge from slave
control register
last byte
no acknowledge from master
STOP condition
002aab206
</details>

Fig 13. Read control register

## 8. Application design-in information

![](images/page_11_image_body_4.jpg)

<details>
<summary>text_image</summary>

VDD = 2.7 V to 5.5 V
SDA
SCL
I²C/SMBus master
RESET
VDD = 3.3 V
SD0
SC0
SD1
SC1
SD2
SC2
SD3
SC3
PCA9548A
V = 2.7 V to 5.5 V
channel 0
V = 2.7 V to 5.5 V
channel 1
V = 2.7 V to 5.5 V
channel 2
V = 2.7 V to 5.5 V
channel 3
V = 2.7 V to 5.5 V
channel 4
V = 2.7 V to 5.5 V
channel 5
V = 2.7 V to 5.5 V
channel 6
V = 2.7 V to 5.5 V
channel 7
A2
A1
A0
VSS
SD7
SC7
002aab203
</details>

Fig 14. Typical application

## 9. Limiting values

Table 5. Limiting values

In accordance with the Absolute Maximum Rating System (IEC 60134). Voltages are referenced to V<sub>SS</sub> (ground = 0 V).

| Symbol | Parameter | Conditions | Min | Max | Unit |
| --- | --- | --- | --- | --- | --- |
| $V_{DD}$ | supply voltage |  | -0.5 | +7.0 | V |
| $V_I$ | input voltage |  | -0.5 | +7.0 | V |
| $I_I$ | input current |  | - | ±20 | mA |
| $I_O$ | output current |  | - | ±25 | mA |
| $I_{DD}$ | supply current |  | - | ±100 | mA |
| $I_{SS}$ | ground supply current |  | - | ±100 | mA |
| $P_{tot}$ | total power dissipation |  | - | 400 | mW |
| $T_{j(max)}$ | maximum junction temperature |  | [1] - | 125 | °C |
| $T_{stg}$ | storage temperature |  | -60 | +150 | °C |
| $T_{amb}$ | ambient temperature | operating | -40 | +85 | °C |

[1] The performance capability of a high-performance integrated circuit in conjunction with its thermal environment can create junction temperatures which are detrimental to reliability. The maximum junction temperature of this integrated circuit should not exceed 125 C.

## 10. Thermal characteristics

Table 6. Thermal characteristics

<table><tr><td>Symbol</td><td>Parameter</td><td>Conditions</td><td>Typ</td><td>Unit</td></tr><tr><td rowspan="3"> $R_{th(j-a)}$ </td><td rowspan="3">thermal resistance from junction to ambient</td><td>HVQFN24 package</td><td>40</td><td>°C/W</td></tr><tr><td>SO24 package</td><td>77</td><td>°C/W</td></tr><tr><td>TSSOP24 package</td><td>128</td><td>°C/W</td></tr></table>

## 11. Static characteristics

Table 7. Static characteristics at $\mathsf { V _ { D D } } = 2 . 3 \; \mathsf { V }$ to 3.6 V

$V_{SS}=O V; T_{amb}=-40^{\circ}C to +85^{\circ}C;$ unless otherwise specified. See Table 8 on page 15 for $V _ { D D }   =   4 . 5 ^ { \circ }$ V to 5.5 V.<sup>[1]</sup>

<table><tr><td>Symbol</td><td>Parameter</td><td>Conditions</td><td>Min</td><td>Typ</td><td>Max</td><td>Unit</td></tr><tr><td colspan="7">Supply</td></tr><tr><td> $V_{DD}$ </td><td>supply voltage</td><td></td><td>2.3</td><td>-</td><td>3.6</td><td>V</td></tr><tr><td> $I_{DD}$ </td><td>supply current</td><td>operating mode;  $V_{DD}=3.6 V$ ; no load; $V_I=V_{DD} or V_{SS}; f_{SCL}=100 kHz$ </td><td>-</td><td>30</td><td>50</td><td>μA</td></tr><tr><td> $I_{stb}$ </td><td>standby current</td><td>standby mode;  $V_{DD}=3.6 V$ ; no load; $V_I=V_{DD} or V_{SS}$ </td><td>-</td><td>0.1</td><td>1</td><td>μA</td></tr><tr><td> $V_{POR}$ </td><td>power-on reset voltage</td><td>no load;  $V_I=V_{DD} or V_{SS}$ </td><td>[2]</td><td>1.6</td><td>2.1</td><td>V</td></tr><tr><td colspan="7">Input SCL; input/output SDA</td></tr><tr><td> $V_{IL}$ </td><td>LOW-level input voltage</td><td></td><td>-0.5</td><td>-</td><td>+0.3 $V_{DD}$ </td><td>V</td></tr><tr><td> $V_{IH}$ </td><td>HIGH-level input voltage</td><td></td><td>0.7 $V_{DD}$ </td><td>-</td><td>6</td><td>V</td></tr><tr><td rowspan="2"> $I_{OL}$ </td><td rowspan="2">LOW-level output current</td><td> $V_{OL}=0.4 V$ </td><td>3</td><td>6</td><td>-</td><td>mA</td></tr><tr><td> $V_{OL}=0.6 V$ </td><td>6</td><td>9</td><td>-</td><td>mA</td></tr><tr><td> $I_L$ </td><td>leakage current</td><td> $V_I=V_{DD} or V_{SS}$ </td><td>-1</td><td>-</td><td>+1</td><td>μA</td></tr><tr><td> $C_i$ </td><td>input capacitance</td><td> $V_I=V_{SS}$ </td><td>-</td><td>15</td><td>21</td><td>pF</td></tr><tr><td colspan="7">Select inputs A0 to A2, RESET</td></tr><tr><td> $V_{IL}$ </td><td>LOW-level input voltage</td><td></td><td>-0.5</td><td>-</td><td>+0.3 $V_{DD}$ </td><td>V</td></tr><tr><td> $V_{IH}$ </td><td>HIGH-level input voltage</td><td></td><td>0.7 $V_{DD}$ </td><td>-</td><td>6</td><td>V</td></tr><tr><td> $I_{LI}$ </td><td>input leakage current</td><td>pin at  $V_{DD}$  or  $V_{SS}$ </td><td>-1</td><td>-</td><td>+1</td><td>μA</td></tr><tr><td> $C_i$ </td><td>input capacitance</td><td> $V_I=V_{SS}$ </td><td>-</td><td>2</td><td>5</td><td>pF</td></tr><tr><td colspan="7">Pass gate</td></tr><tr><td rowspan="2"> $R_{on}$ </td><td rowspan="2">ON-state resistance</td><td> $V_{DD}=3.0 V to 3.6 V; V_O=0.4 V;$  $I_O=15 mA$ </td><td>5</td><td>11</td><td>30</td><td>Ω</td></tr><tr><td> $V_{DD}=2.3 V to 2.7 V; V_O=0.4 V;$  $I_O=10 mA$ </td><td>7</td><td>16</td><td>55</td><td>Ω</td></tr><tr><td rowspan="4"> $V_{o(sw)}$ </td><td rowspan="4">switch output voltage</td><td> $V_{i(sw)}=V_{DD}=3.3 V; I_{o(sw)}=-100 μA$ </td><td>-</td><td>1.9</td><td>-</td><td>V</td></tr><tr><td> $V_{i(sw)}=V_{DD}=3.0 V to 3.6 V;$  $I_{o(sw)}=-100 μA$ </td><td>1.6</td><td>-</td><td>2.8</td><td>V</td></tr><tr><td> $V_{i(sw)}=V_{DD}=2.5 V; I_{o(sw)}=-100 μA$ </td><td>-</td><td>1.5</td><td>-</td><td>V</td></tr><tr><td> $V_{i(sw)}=V_{DD}=2.3 V to 2.7 V;$  $I_{o(sw)}=-100 μA$ </td><td>1.1</td><td>-</td><td>2.0</td><td>V</td></tr><tr><td> $I_L$ </td><td>leakage current</td><td> $V_I=V_{DD} or V_{SS}$ </td><td>-1</td><td>-</td><td>+1</td><td>μA</td></tr><tr><td> $C_{io}$ </td><td>input/output capacitance</td><td> $V_I=V_{SS}$ </td><td>-</td><td>3</td><td>5</td><td>pF</td></tr></table>

[1] For operation between published voltage ranges, refer to the worst-case parameter in both ranges.

[2] $\nabla _ { \mathsf { D D } }$ must be lowered to 0.2 V in order to reset part.

Table 8. Static characteristics at $\mathsf { V _ { D D } } = 4 . 5 \; \mathsf { V }$ to 5.5 V

$V _ { \mathcal { S S } }   =   O V ;$ $T _ { a m b } = - 4 0 ^ { \circ } C$ to +85 C; unless otherwise specified. See Table 7 on page 14 for $V _ { D D }   =   2 . 3 \mathrm { ~ V ~ }$ to 3.6 $V ^ { [ 7 ] }$

<table><tr><td>Symbol</td><td>Parameter</td><td>Conditions</td><td>Min</td><td>Typ</td><td>Max</td><td>Unit</td></tr><tr><td colspan="7">Supply</td></tr><tr><td> $V_{DD}$ </td><td>supply voltage</td><td></td><td>4.5</td><td>-</td><td>5.5</td><td>V</td></tr><tr><td> $I_{DD}$ </td><td>supply current</td><td>operating mode;  $V_{DD}= 5.5 V$ ; no load;  $V_I= V_{DD} or V_{SS}$ ;  $f_{SCL}= 100 kHz$ </td><td>-</td><td>65</td><td>100</td><td>μA</td></tr><tr><td> $I_{stb}$ </td><td>standby current</td><td>standby mode;  $V_{DD}= 5.5 V$ ; no load;  $V_I= V_{DD} or V_{SS}$ </td><td>-</td><td>0.2</td><td>1</td><td>μA</td></tr><tr><td> $V_{POR}$ </td><td>power-on reset voltage</td><td>no load;  $V_I= V_{DD} or V_{SS}$ </td><td>[2]</td><td>1.7</td><td>2.1</td><td>V</td></tr><tr><td colspan="7">Input SCL; input/output SDA</td></tr><tr><td> $V_{IL}$ </td><td>LOW-level input voltage</td><td></td><td>-0.5</td><td>-</td><td>+0.3 $V_{DD}$ </td><td>V</td></tr><tr><td> $V_{IH}$ </td><td>HIGH-level input voltage</td><td></td><td>0.7 $V_{DD}$ </td><td>-</td><td>6</td><td>V</td></tr><tr><td rowspan="2"> $I_{OL}$ </td><td rowspan="2">LOW-level output current</td><td> $V_{OL}= 0.4 V$ </td><td>3</td><td>-</td><td>-</td><td>mA</td></tr><tr><td> $V_{OL}= 0.6 V$ </td><td>6</td><td>-</td><td>-</td><td>mA</td></tr><tr><td> $I_{IL}$ </td><td>LOW-level input current</td><td> $V_I= V_{SS}$ </td><td>-1</td><td>-</td><td>+1</td><td>μA</td></tr><tr><td> $I_{IH}$ </td><td>HIGH-level input current</td><td> $V_I= V_{DD}$ </td><td>-1</td><td>-</td><td>+1</td><td>μA</td></tr><tr><td> $C_i$ </td><td>input capacitance</td><td> $V_I= V_{SS}$ </td><td>-</td><td>15</td><td>21</td><td>pF</td></tr><tr><td colspan="7">Select inputs A0 to A2, RESET</td></tr><tr><td> $V_{IL}$ </td><td>LOW-level input voltage</td><td></td><td>-0.5</td><td>-</td><td>+0.3 $V_{DD}$ </td><td>V</td></tr><tr><td> $V_{IH}$ </td><td>HIGH-level input voltage</td><td></td><td>0.7 $V_{DD}$ </td><td>-</td><td>6</td><td>V</td></tr><tr><td> $I_{LI}$ </td><td>input leakage current</td><td>pin at  $V_{DD}\ or \ V_{SS}$ </td><td>-1</td><td>-</td><td>+1</td><td>μA</td></tr><tr><td> $C_i$ </td><td>input capacitance</td><td> $V_I= V_{SS}$ </td><td>-</td><td>2</td><td>5</td><td>pF</td></tr><tr><td colspan="7">Pass gate</td></tr><tr><td> $R_{on}$ </td><td>ON-state resistance</td><td> $V_{DD}= 4.5 V to 5.5 V; V_O= 0.4 V;$  $I_O= 15 mA$ </td><td>4</td><td>9</td><td>24</td><td>Ω</td></tr><tr><td rowspan="2"> $V_{o(sw)}$ </td><td rowspan="2">switch output voltage</td><td> $V_{i(sw)}= V_{DD}= 5.0 V;$  $I_{o(sw)}=-100 μA$ </td><td>-</td><td>3.6</td><td>-</td><td>V</td></tr><tr><td> $V_{i(sw)}= V_{DD}= 4.5 V to 5.5 V;$  $I_{o(sw)}=-100 μA$ </td><td>2.6</td><td>-</td><td>4.5</td><td>V</td></tr><tr><td> $I_L$ </td><td>leakage current</td><td> $V_I= V_{DD} or V_{SS}$ </td><td>-1</td><td>-</td><td>+1</td><td>μA</td></tr><tr><td> $C_{io}$ </td><td>input/output capacitance</td><td> $V_I= V_{SS}$ </td><td>-</td><td>3</td><td>5</td><td>pF</td></tr></table>

[1] For operation between published voltage ranges, refer to the worst-case parameter in both ranges.

[2] $\nabla _ { \mathsf { D D } }$ must be lowered to 0.2 V in order to reset part.

## 12. Dynamic characteristics

Table 9. Dynamic characteristics

<table><tr><td rowspan="2">Symbol</td><td rowspan="2">Parameter</td><td rowspan="2">Conditions</td><td colspan="2">Standard-mode I2C-bus</td><td colspan="2">Fast-mode I2C-bus</td><td rowspan="2">Unit</td></tr><tr><td>Min</td><td>Max</td><td>Min</td><td>Max</td></tr><tr><td> $t_{PD}$ </td><td>propagation delay</td><td>from SDA to SDx, or SCL to SCx</td><td>-</td><td>0.3[1]</td><td>-</td><td>0.3[1]</td><td>ns</td></tr><tr><td> $f_{SCL}$ </td><td>SCL clock frequency</td><td></td><td>0</td><td>100</td><td>0</td><td>400</td><td>kHz</td></tr><tr><td> $t_{BUF}$ </td><td>bus free time between a STOP and START condition</td><td></td><td>4.7</td><td>-</td><td>1.3</td><td>-</td><td>μs</td></tr><tr><td> $t_{HD;STA}$ </td><td>hold time (repeated) START condition</td><td></td><td>[2]</td><td>4.0</td><td>-</td><td>0.6</td><td>- μs</td></tr><tr><td> $t_{LOW}$ </td><td>LOW period of the SCL clock</td><td></td><td>4.7</td><td>-</td><td>1.3</td><td>-</td><td>μs</td></tr><tr><td> $t_{HIGH}$ </td><td>HIGH period of the SCL clock</td><td></td><td>4.0</td><td>-</td><td>0.6</td><td>-</td><td>μs</td></tr><tr><td> $t_{SU;STA}$ </td><td>set-up time for a repeated START condition</td><td></td><td>4.7</td><td>-</td><td>0.6</td><td>-</td><td>μs</td></tr><tr><td> $t_{SU;STO}$ </td><td>set-up time for STOP condition</td><td></td><td>4.0</td><td>-</td><td>0.6</td><td>-</td><td>μs</td></tr><tr><td> $t_{HD;DAT}$ </td><td>data hold time</td><td></td><td>0[3]</td><td>[4]</td><td>0[3]</td><td>[4]</td><td>μs</td></tr><tr><td> $t_{SU;DAT}$ </td><td>data set-up time</td><td></td><td>250</td><td>-</td><td>100</td><td>-</td><td>ns</td></tr><tr><td> $t_r$ </td><td>rise time of both SDA and SCL signals</td><td></td><td>-</td><td>1000</td><td>20 + 0.1 $C_b^{[5]}$ </td><td>300</td><td>ns</td></tr><tr><td> $t_f$ </td><td>fall time of both SDA and SCL signals</td><td></td><td>-</td><td>300</td><td>20 + 0.1 $C_b^{[5]}$ </td><td>300</td><td>ns</td></tr><tr><td> $C_b$ </td><td>capacitive load for each bus line</td><td></td><td>-</td><td>400</td><td>-</td><td>400</td><td>pF</td></tr><tr><td> $t_{SP}$ </td><td>pulse width of spikes that must be suppressed by the input filter</td><td></td><td>-</td><td>50</td><td>-</td><td>50</td><td>ns</td></tr><tr><td rowspan="2"> $t_{VD;DAT}$ </td><td rowspan="2">data valid time</td><td>HIGH-to-LOW</td><td>[6]</td><td>-</td><td>1</td><td>-</td><td>μs</td></tr><tr><td>LOW-to-HIGH</td><td>[6]</td><td>-</td><td>0.6</td><td>-</td><td>0.6 μs</td></tr><tr><td> $t_{VD;ACK}$ </td><td>data valid acknowledge time</td><td></td><td>-</td><td>1</td><td>-</td><td>1</td><td>μs</td></tr><tr><td colspan="8">RESET</td></tr><tr><td> $t_{w(rst)L}$ </td><td>LOW-level reset time</td><td></td><td>4</td><td>-</td><td>4</td><td>-</td><td>ns</td></tr><tr><td> $t_{rst}$ </td><td>reset time</td><td>SDA clear</td><td>-</td><td>500</td><td>-</td><td>500</td><td>ns</td></tr><tr><td> $t_{REC;STA}$ </td><td>recovery time to START condition</td><td></td><td>0</td><td>-</td><td>0</td><td>-</td><td>ns</td></tr></table>

[1] Pass gate propagation delay is calculated from the 20  typical $\mathsf { R _ { o n } }$ and the 15 pF load capacitance.

[2] After this period, the first clock pulse is generated.

[3] A device must internally provide a hold time of at least 300 ns for the SDA signal (referred to the $V _ { \sf H ( m i n ) }$ of the SCL signal) in order to bridge the undefined region of the falling edge of SCL.

[4] The maximum $\mathsf { t _ { H D ; D A T } }$ could be 3.45 $\mu \mathbf { S }$ and $0 . 9 ~ \mu \mathbf { s }$ for Standard-mode and Fast-mode, but must be less than the maximum of t<sub>VD</sub>;DAT or t<sub>VD</sub>;ACK by a transition time. This maximum must only be met if the device does not stretch the LOW period $( \mathfrak { t } _ { \mathsf { L O W } } )$ of the SCL signal. If the clock stretches the SCL, the data must be valid by the set-up time before it releases the clock.

[5] $\mathsf { C _ { b } }$ = total capacitance of one bus line in pF.

[6] Measurements taken with 1 k pull-up resistor and 50 pF load.

**8-channel I**<strong><sup>2</sup></strong>**C-bus switch with reset**

![](images/page_16_chart_body_3.jpg)

<details>
<summary>wireframe</summary>

| Signal | Time Interval | Value |
| --- | --- | --- |
| SDA | tBUF | 0.7 x VDD |
| SDA | tBUF | 0.3 x VDD |
| SCL | tHD;STA | 0.7 x VDD |
| SCL | tHD;DAT | 0.3 x VDD |
| SCL | tHIGH | 0.7 x VDD |
| SCL | tSU;DAT | 0.3 x VDD |
| SCL | Sr | 0.7 x VDD |
| SCL | tSU;STA | 0.3 x VDD |
| SCL | tSU;STO | 0.7 x VDD |
| SCL | P | 0.3 x VDD |
</details>

Fig 15. Definition of timing on the I<sup>2</sup>C-bus

![](images/page_16_image_body_5.jpg)

<details>
<summary>text_image</summary>

START
ACK or read cycle
SCL
SDA
30 %
τrst
RESET
50 % 50 % 50 %
tREC;STA
tw(rst)L
002aac549
</details>

Fig 16. Definition of RESET timing

| protocol | START condition (S) | bit 7 MSB (A7) | bit 6 (A6) |  |
| --- | --- | --- | --- | --- |

| bit 0(R/W) | acknowledge(A) | STOP condition(P) |  |
| --- | --- | --- | --- |

![](images/page_16_image_body_9.jpg)

<details>
<summary>text_image</summary>

tSU;STA
tLOW
tHIGH
1 / fSCL
SCL
tBUF
tr
tf
SDA
tHD;STA
tSU;DAT
tHD;DAT
</details>

![](images/page_16_chart_body_10.jpg)

<details>
<summary>line</summary>

| Signal | Voltage Level |
| --- | --- |
| Top Waveform | \(0.7 \times V_{DD}\) |
| Bottom Waveform | \(0.3 \times V_{DD}\) |
</details>

002aab175

Fig 17. I<sup>2</sup>C-bus timing diagram

## 13. Package outline

**SO24: plastic small outline package; 24 leads; body width 7.5 mm**

**SOT137-1**

![](images/page_17_image_body_6.jpg)

<details>
<summary>text_image</summary>

D
y
</details>

![](images/page_17_image_body_7.jpg)

<details>
<summary>text_image</summary>

E
A
X
C
H_E
≡ v Ⓜ A
</details>

![](images/page_17_image_body_8.jpg)

<details>
<summary>text_image</summary>

Z
24
pin 1 index
1
13
12
e
bp
⊕ w Ⓜ
</details>

![](images/page_17_image_body_9.jpg)

<details>
<summary>text_image</summary>

A₂
A₁
Q
(A₃)
A
θ
Lₚ
L
detail X
</details>

![](images/page_17_image_body_10.jpg)

DIMENSIONS (inch dimensions are derived from the original mm dimensions)

<table><tr><td>UNIT</td><td>A max.</td><td> $A_1$ </td><td> $A_2$ </td><td> $A_3$ </td><td> $b_p$ </td><td>c</td><td> $D^{(1)}$ </td><td> $E^{(1)}$ </td><td>e</td><td> $H_E$ </td><td>L</td><td> $L_p$ </td><td>Q</td><td>v</td><td>w</td><td>y</td><td> $Z^{(1)}$ </td><td>θ</td></tr><tr><td>mm</td><td>2.65</td><td>0.30.1</td><td>2.452.25</td><td>0.25</td><td>0.490.36</td><td>0.320.23</td><td>15.615.2</td><td>7.67.4</td><td>1.27</td><td>10.6510.00</td><td>1.4</td><td>1.10.4</td><td>1.11.0</td><td>0.25</td><td>0.25</td><td>0.1</td><td>0.90.4</td><td rowspan="2"> $8^{\circ}$  $0^{\circ}$ </td></tr><tr><td>inches</td><td>0.1</td><td>0.0120.004</td><td>0.0960.089</td><td>0.01</td><td>0.0190.014</td><td>0.0130.009</td><td>0.610.60</td><td>0.300.29</td><td>0.05</td><td>0.4190.394</td><td>0.055</td><td>0.0430.016</td><td>0.0430.039</td><td>0.01</td><td>0.01</td><td>0.004</td><td>0.0350.016</td></tr></table>

## Note

1. Plastic or metal protrusions of 0.15 mm (0.006 inch) maximum per side are not included.

<table><tr><td rowspan="2">OUTLINE VERSION</td><td colspan="4">REFERENCES</td><td rowspan="2">EUROPEAN PROJECTION</td><td rowspan="2">ISSUE DATE</td></tr><tr><td>IEC</td><td>JEDEC</td><td>JEITA</td><td></td></tr><tr><td>SOT137-1</td><td>075E05</td><td>MS-013</td><td></td><td></td><td></td><td>99-12-2703-02-19</td></tr></table>

Fig 18. Package outline SOT137-1 (SO24)

**TSSOP24: plastic thin shrink small outline package; 24 leads; body width 4.4 mm**

**SOT355-1**

![](images/page_18_image_body_5.jpg)

<details>
<summary>text_image</summary>

D
y
</details>

![](images/page_18_image_body_6.jpg)

<details>
<summary>text_image</summary>

E
A
X
c
H_E
≡ v Ⓜ A
</details>

![](images/page_18_image_body_7.jpg)

<details>
<summary>text_image</summary>

Z
24
13
pin 1 index
1
12
e
bp
⊕ w Ⓜ
</details>

![](images/page_18_image_body_8.jpg)

<details>
<summary>text_image</summary>

A₂
A₁
Q
(A₃)
A
θ
Lₚ
L
detail X
</details>

![](images/page_18_image_body_9.jpg)

DIMENSIONS (mm are the original dimensions)

| UNIT | A max. | $A_1$ | $A_2$ | $A_3$ | $b_p$ | c | $D^{(1)}$ | $E^{(2)}$ | e | $H_E$ | L | $L_p$ | Q | v | w | y | $Z^{(1)}$ | θ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mm | 1.1 | 0.150.05 | 0.950.80 | 0.25 | 0.300.19 | 0.20.1 | 7.97.7 | 4.54.3 | 0.65 | 6.66.2 | 1 | 0.750.50 | 0.40.3 | 0.2 | 0.13 | 0.1 | 0.50.2 | $8^\circ$$0^\circ$ |

Notes

1. Plastic or metal protrusions of 0.15 mm maximum per side are not included.

2. Plastic interlead protrusions of 0.25 mm maximum per side are not included.

<table><tr><td rowspan="2">OUTLINE VERSION</td><td colspan="4">REFERENCES</td><td rowspan="2">EUROPEAN PROJECTION</td><td rowspan="2">ISSUE DATE</td></tr><tr><td>IEC</td><td>JEDEC</td><td>JEITA</td><td></td></tr><tr><td>SOT355-1</td><td></td><td>MO-153</td><td></td><td></td><td></td><td>99-12-2703-02-19</td></tr></table>

Fig 19. Package outline SOT355-1 (TSSOP24)

**HVQFN24: plastic thermal enhanced very thin quad flat package; no leads; 24 terminals; body 4 x 4 x 0.85 mm**

**SOT616-1**

![](images/page_19_image_body_5.jpg)

<details>
<summary>text_image</summary>

terminal 1
index area
D
B A
E
</details>

![](images/page_19_image_body_6.jpg)

<details>
<summary>text_image</summary>

A
A₁
C
detail X
</details>

![](images/page_19_image_body_7.jpg)

<details>
<summary>text_image</summary>

e1
7
e
1/2 e
b
12
L
6
Eh
1
terminal 1
index area
24
Dh
19
13
e
e2
1/2 e
18
</details>

![](images/page_19_image_body_8.jpg)

<details>
<summary>flowchart</summary>

```mermaid
graph LR
  A["C"] --> B["y"]
  B --> C["x"]
  D["// y1 C"] --> E["Stacked Data Points"]
```
</details>

![](images/page_19_image_body_9.jpg)

DIMENSIONS (mm are the original dimensions)

| UNIT | $A^{(1)}$max. | $A_1$ | b | c | $D^{(1)}$ | $D_h$ | $E^{(1)}$ | $E_h$ | e | $e_1$ | $e_2$ | L | v | w | y | $y_1$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mm | 1 | 0.050.00 | 0.300.18 | 0.2 | 4.13.9 | 2.251.95 | 4.13.9 | 2.251.95 | 0.5 | 2.5 | 2.5 | 0.50.3 | 0.1 | 0.05 | 0.05 | 0.1 |

Note

1. Plastic or metal protrusions of 0.075 mm maximum per side are not included.

<table><tr><td rowspan="2">OUTLINE VERSION</td><td colspan="4">REFERENCES</td><td rowspan="2">EUROPEAN PROJECTION</td><td rowspan="2">ISSUE DATE</td></tr><tr><td>IEC</td><td>JEDEC</td><td>JEITA</td><td></td></tr><tr><td>SOT616-1</td><td>---</td><td>MO-220</td><td>---</td><td></td><td></td><td>01-08-0802-10-22</td></tr></table>

Fig 20. Package outline SOT616-1 (HVQFN24)

## 14. Soldering of SMD packages

This text provides a very brief insight into a complex technology. A more in-depth account of soldering ICs can be found in Application Note AN10365 “Surface mount reflow soldering description”.

## 14.1 Introduction to soldering

Soldering is one of the most common methods through which packages are attached to Printed Circuit Boards (PCBs), to form electrical circuits. The soldered joint provides both the mechanical and the electrical connection. There is no single soldering method that is ideal for all IC packages. Wave soldering is often preferred when through-hole and Surface Mount Devices (SMDs) are mixed on one printed wiring board; however, it is not suitable for fine pitch SMDs. Reflow soldering is ideal for the small pitches and high densities that come with increased miniaturization.

## 14.2 Wave and reflow soldering

Wave soldering is a joining technology in which the joints are made by solder coming from a standing wave of liquid solder. The wave soldering process is suitable for the following:

• Through-hole components
• Leaded or leadless SMDs, which are glued to the surface of the printed circuit board

Not all SMDs can be wave soldered. Packages with solder balls, and some leadless packages which have solder lands underneath the body, cannot be wave soldered. Also, leaded SMDs with leads having a pitch smaller than \~0.6 mm cannot be wave soldered, due to an increased probability of bridging.

The reflow soldering process involves applying solder paste to a board, followed by component placement and exposure to a temperature profile. Leaded packages, packages with solder balls, and leadless packages are all reflow solderable.

Key characteristics in both wave and reflow soldering are:

• Board specifications, including the board finish, solder masks and vias
• Package footprints, including solder thieves and orientation
• The moisture sensitivity level of the packages
• Package placement
• Inspection and repair
• Lead-free soldering versus SnPb soldering

## 14.3 Wave soldering

Key characteristics in wave soldering are:

• Process issues, such as application of adhesive and flux, clinching of leads, board transport, the solder wave parameters, and the time during which components are exposed to the wave
• Solder bath specifications, including temperature and impurities

## 14.4 Reflow soldering

Key characteristics in reflow soldering are:

• Lead-free versus SnPb soldering; note that a lead-free reflow process usually leads to higher minimum peak temperatures (see <u>Figure 21</u>) than a SnPb process, thus reducing the process window
• Solder paste printing issues including smearing, release, and adjusting the process window for a mix of large and small components on one board
Reflow temperature profile; this profile includes preheat, reflow (in which the board is heated to the peak temperature) and cooling down. It is imperative that the peak temperature is high enough for the solder to make reliable solder joints (a solder paste characteristic). In addition, the peak temperature must be low enough that the packages and/or boards are not damaged. The peak temperature of the package depends on package thickness and volume and is classified in accordance with <u>Table 10</u> and 11

Table 10. SnPb eutectic process (from J-STD-020C)

<table><tr><td rowspan="3">Package thickness (mm)</td><td colspan="2">Package reflow temperature (°C)</td></tr><tr><td colspan="2">Volume (mm3)</td></tr><tr><td>&lt; 350</td><td>≥ 350</td></tr><tr><td>&lt; 2.5</td><td>235</td><td>220</td></tr><tr><td>≥ 2.5</td><td>220</td><td>220</td></tr></table>

Table 11. Lead-free process (from J-STD-020C)

<table><tr><td rowspan="3">Package thickness (mm)</td><td colspan="3">Package reflow temperature (°C)</td></tr><tr><td colspan="3">Volume (mm3)</td></tr><tr><td>&lt; 350</td><td>350 to 2000</td><td>&gt; 2000</td></tr><tr><td>&lt; 1.6</td><td>260</td><td>260</td><td>260</td></tr><tr><td>1.6 to 2.5</td><td>260</td><td>250</td><td>245</td></tr><tr><td>&gt; 2.5</td><td>250</td><td>245</td><td>245</td></tr></table>

Moisture sensitivity precautions, as indicated on the packing, must be respected at all times.

Studies have shown that small packages reach higher temperatures during reflow soldering, see <u>Figure 21</u>.

**8-channel I**<strong><sup>2</sup></strong>**C-bus switch with reset**

![](images/page_22_chart_body_3.jpg)

<details>
<summary>area</summary>

| Metric | Description |
| --- | --- |
| Y-axis | Temperature |
| X-axis | Time |
| Max Peak Temperature | Maximum peak temperature = MSL limit, damage level |
| Min Peak Temperature | Minimum peak temperature = minimum soldering temperature |
| Peak Temperature | Peak temperature |
</details>

MSL: Moisture Sensitivity Level

Fig 21. Temperature profiles for large and small components

For further information on temperature profiles, refer to Application Note AN10365 “Surface mount reflow soldering description”.

## 15. Soldering: PCB footprints

**Footprint information for reflow soldering of SO24 package**

**SOT137-1**

![](images/page_23_image_body_6.jpg)

<details>
<summary>text_image</summary>

Hx
Gx
P2
(0.125)
(0.125)
By
Ay
Hy
Gy
C
D2 (4x)
P1
D1
</details>

Generic footprint pattern

Refer to the package outline drawing for actual layout

![](images/page_23_image_body_9.jpg)

solder land

occupied area

DIMENSIONS in mm

| P1 | P2 | Ay | By | C | D1 | D2 | Gx | Gy | Hx | Hy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1.270 | 1.320 | 11.200 | 6.400 | 2.400 | 0.700 | 0.800 | 15.120 | 8.600 | 17.000 | 11.450 |

Fig 22. PCB footprint for SOT137-1 (SO24); reflow soldering

sot137-1\_fr

**Footprint information for reflow soldering of TSSOP24 package**

**SOT355-1**

![](images/page_24_image_body_5.jpg)

<details>
<summary>text_image</summary>

Hx
Gx
P2
(0.125)
(0.125)
By
Ay
Hy
Gy
C
D2 (4x)
P1
D1
</details>

Generic footprint pattern

Refer to the package outline drawing for actual layout

![](images/page_24_image_body_8.jpg)

solder land

occupied area

DIMENSIONS in mm

| P1 | P2 | Ay | By | C | D1 | D2 | Gx | Gy | Hx | Hy |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0.650 | 0.750 | 7.200 | 4.500 | 1.350 | 0.400 | 0.600 | 8.200 | 5.300 | 8.600 | 7.450 |

Fig 23. PCB footprint for SOT355-1 (TSSOP24); reflow soldering

sot355-1\_fr

Footprint information for reflow soldering of HVQFN24 package

SOT616-1

![](images/page_25_image_body_5.jpg)

<details>
<summary>text_image</summary>

Hx
Gx
D
P
0.025
C
0.025
(0.105)
Hy Gy
nSPx
SPx
SPy
SPy tot
nSPy
SPx tot
SLy By Ay
SLx
Bx
Ax
</details>

Generic footprint pattern

Refer to the package outline drawing for actual layout

![](images/page_25_image_body_8.jpg)

solder land

![](images/page_25_image_body_10.jpg)

solder paste deposit

![](images/page_25_image_body_12.jpg)

solder land plus solder paste

occupied area

| nSPx | nSPy |
| --- | --- |
| 2 | 2 |

Dimensions in mm

<table><tr><td>P</td><td>Ax</td><td>Ay</td><td>Bx</td><td>By</td><td>C</td><td>D</td><td>SLx</td><td>SLy</td><td>SPx tot</td><td>SPy tot</td><td>SPx</td><td>SPy</td><td>Gx</td><td>Gy</td><td>Hx</td><td>Hy</td></tr><tr><td>0.500</td><td>5.000</td><td>5.000</td><td>3.200</td><td>3.200</td><td>0.900</td><td>0.240</td><td>2.100</td><td>2.100</td><td>1.200</td><td>1.200</td><td>0.450</td><td>0.450</td><td>4.300</td><td>4.300</td><td>5.250</td><td>5.250</td></tr><tr><td>Issue date</td><td colspan="2">-07-05-07-09-06-15</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>sot616-1_fr</td></tr></table>

Fig 24. PCB footprint for SOT616-1 (HVQFN24); reflow soldering

## 16. Abbreviations

Table 12. Abbreviations

| Acronym | Description |
| --- | --- |
| CDM | Charged Device Model |
| ESD | ElectroStatic Discharge |
| HBM | Human Body Model |
| IC | Integrated Circuit |
| $I^2C$-bus | Inter-Integrated Circuit bus |
| I/O | Input/Output |
| LSB | Least Significant Bit |
| MSB | Most Significant Bit |
| PCB | Printed-Circuit Board |
| POR | Power-On Reset |
| SMBus | System Management Bus |

## 17. Revision history

Table 13. Revision history

<table><tr><td>Document ID</td><td>Release date</td><td>Data sheet status</td><td>Change notice</td><td>Supersedes</td></tr><tr><td>PCA9548A v.4</td><td>20130215</td><td>Product data sheet</td><td>-</td><td>PCA9548A v.3</td></tr><tr><td>Modifications:</td><td colspan="4">Section 1 “General description”, third paragraph corrected from “5 V tolerant” to “6 V tolerant”Section 2 “Features and benefits”:13th bullet item: corrected from “5 V tolerant” to “6 V tolerant”15th bullet item: deleted phrase “200 V MM per JESD22-A115”Table 1 “Ordering information”: added column “Topside marking”Table 2 “Ordering options” re-writtenTable 5 “Limiting values”: added  $T_{j(max)}$  limitsAdded Section 10 “Thermal characteristics”Table 7 “Static characteristics at  $V_{DD} = 2.3$  V to 3.6 V”, sub-section “Select inputs A0 to A2, RESET”: Max value for  $V_{IH}$  corrected from “ $\overline{V_{DD}} + 0.5$  V” to “6 V”Table 8 “Static characteristics at  $V_{DD} = 4.5$  V to 5.5 V”, sub-section “Select inputs A0 to A2, RESET”: Max value for  $V_{IH}$  corrected from “ $\overline{V_{DD}} + 0.5$  V” to “6 V”Table 9 “Dynamic characteristics”: $t_{HD;DAT}$  Max value for Standard-mode changed from “3.45 μs” to “(reference to Table note [4])” $t_{HD;DAT}$  Max value for Fast-mode changed from “0.9 μs” to “(reference to Table note [4])”added (new) Table note [4]sub-section “ $\overline{RESET}$ ”:  $t_{rst}$  Min corrected from “500 ns” to “-” (both Standard-mode and Fast-mode)sub-section “ $\overline{RESET}$ ”:  $t_{rst}$  Min corrected from “-” to “500 ns” (both Standard-mode and Fast-mode)Added Section 15 “Soldering: PCB footprints”</td></tr><tr><td>PCA9548A v.3</td><td>20090707</td><td>Product data sheet</td><td>-</td><td>PCA9548A v.2</td></tr><tr><td>PCA9548A v.2</td><td>20060925</td><td>Product data sheet</td><td>-</td><td>PCA9548A v.1</td></tr><tr><td>PCA9548A v.1</td><td>20050415</td><td>Product data sheet</td><td>-</td><td>-</td></tr></table>

## 18. Legal information

## 18.1 Data sheet status

| Document status[1][2] | Product status[3] | Definition |
| --- | --- | --- |
| Objective [short] data sheet | Development | This document contains data from the objective specification for product development. |
| Preliminary [short] data sheet | Qualification | This document contains data from the preliminary specification. |
| Product [short] data sheet | Production | This document contains the product specification. |

[1] Please consult the most recently issued document before initiating or completing a design.

[2] The term ‘short data sheet’ is explained in section “Definitions”.

[3] The product status of device(s) described in this document may have changed since this document was published and may differ in case of multiple devices. The latest product status information is available on the Internet at URL [http://www.nxp.com](http://www.nxp.com).

## 18.2 Definitions

**Draft —** The document is a draft version only. The content is still under internal review and subject to formal approval, which may result in modifications or additions. NXP Semiconductors does not give any representations or warranties as to the accuracy or completeness of information included herein and shall have no liability for the consequences of use of such information.

**Short data sheet —** A short data sheet is an extract from a full data sheet with the same product type number(s) and title. A short data sheet is intended for quick reference only and should not be relied upon to contain detailed and full information. For detailed and full information see the relevant full data sheet, which is available on request via the local NXP Semiconductors sales office. In case of any inconsistency or conflict with the short data sheet, the full data sheet shall prevail.

**Product specification —** The information and data provided in a Product data sheet shall define the specification of the product as agreed between NXP Semiconductors and its customer, unless NXP Semiconductors and customer have explicitly agreed otherwise in writing. In no event however, shall an agreement be valid in which the NXP Semiconductors product is deemed to offer functions and qualities beyond those described in the Product data sheet.

## 18.3 Disclaimers

**Limited warranty and liability —** Information in this document is believed to be accurate and reliable. However, NXP Semiconductors does not give any representations or warranties, expressed or implied, as to the accuracy or completeness of such information and shall have no liability for the consequences of use of such information. NXP Semiconductors takes no responsibility for the content in this document if provided by an information source outside of NXP Semiconductors.

In no event shall NXP Semiconductors be liable for any indirect, incidental, punitive, special or consequential damages (including - without limitation - lost profits, lost savings, business interruption, costs related to the removal or replacement of any products or rework charges) whether or not such damages are based on tort (including negligence), warranty, breach of contract or any other legal theory.

Notwithstanding any damages that customer might incur for any reason whatsoever, NXP Semiconductors’ aggregate and cumulative liability towards customer for the products described herein shall be limited in accordance with the Terms and conditions of commercial sale of NXP Semiconductors.

**Right to make changes —** NXP Semiconductors reserves the right to make changes to information published in this document, including without limitation specifications and product descriptions, at any time and without notice. This document supersedes and replaces all information supplied prior to the publication hereof.

**Suitability for use —** NXP Semiconductors products are not designed, authorized or warranted to be suitable for use in life support, life-critical or safety-critical systems or equipment, nor in applications where failure or malfunction of an NXP Semiconductors product can reasonably be expected to result in personal injury, death or severe property or environmental damage. NXP Semiconductors and its suppliers accept no liability for inclusion and/or use of NXP Semiconductors products in such equipment or applications and therefore such inclusion and/or use is at the customer’s own risk.

**Applications —** Applications that are described herein for any of these products are for illustrative purposes only. NXP Semiconductors makes no representation or warranty that such applications will be suitable for the specified use without further testing or modification.

Customers are responsible for the design and operation of their applications and products using NXP Semiconductors products, and NXP Semiconductors accepts no liability for any assistance with applications or customer product design. It is customer’s sole responsibility to determine whether the NXP Semiconductors product is suitable and fit for the customer’s applications and products planned, as well as for the planned application and use of customer’s third party customer(s). Customers should provide appropriate design and operating safeguards to minimize the risks associated with their applications and products.

NXP Semiconductors does not accept any liability related to any default, damage, costs or problem which is based on any weakness or default in the customer’s applications or products, or the application or use by customer’s third party customer(s). Customer is responsible for doing all necessary testing for the customer’s applications and products using NXP Semiconductors products in order to avoid a default of the applications and the products or of the application or use by customer’s third party customer(s). NXP does not accept any liability in this respect.

**Limiting values —** Stress above one or more limiting values (as defined in the Absolute Maximum Ratings System of IEC 60134) will cause permanent damage to the device. Limiting values are stress ratings only and (proper) operation of the device at these or any other conditions above those given in the Recommended operating conditions section (if present) or the Characteristics sections of this document is not warranted. Constant or repeated exposure to limiting values will permanently and irreversibly affect the quality and reliability of the device.

**Terms and conditions of commercial sale —** NXP Semiconductors products are sold subject to the general terms and conditions of commercial sale, as published at [http://www.nxp.com/profile/terms](http://www.nxp.com/profile/terms), unless otherwise agreed in a valid written individual agreement. In case an individual agreement is concluded only the terms and conditions of the respective agreement shall apply. NXP Semiconductors hereby expressly objects to applying the customer’s general terms and conditions with regard to the purchase of NXP Semiconductors products by customer.

**No offer to sell or license —** Nothing in this document may be interpreted or construed as an offer to sell products that is open for acceptance or the grant, conveyance or implication of any license under any copyrights, patents or other industrial or intellectual property rights.

**Export control —** This document as well as the item(s) described herein may be subject to export control regulations. Export might require a prior authorization from competent authorities.

**Non-automotive qualified products —** Unless this data sheet expressly states that this specific NXP Semiconductors product is automotive qualified, the product is not suitable for automotive use. It is neither qualified nor tested in accordance with automotive testing or application requirements. NXP Semiconductors accepts no liability for inclusion and/or use of non-automotive qualified products in automotive equipment or applications.

In the event that customer uses the product for design-in and use in automotive applications to automotive specifications and standards, customer (a) shall use the product without NXP Semiconductors’ warranty of the product for such automotive applications, use and specifications, and (b) whenever customer uses the product for automotive applications beyond NXP Semiconductors’ specifications such use shall be solely at customer’s

own risk, and (c) customer fully indemnifies NXP Semiconductors for any liability, damages or failed product claims resulting from customer design and use of the product for automotive applications beyond NXP Semiconductors’ standard warranty and NXP Semiconductors’ product specifications.

**Translations —** A non-English (translated) version of a document is for reference only. The English version shall prevail in case of any discrepancy between the translated and English versions.

## 18.4 Trademarks

Notice: All referenced brands, product names, service names and trademarks are the property of their respective owners.

I<strong><sup>2</sup></strong>**C-bus —** logo is a trademark of NXP B.V.

## 19. Contact information

For more information, please visit: <strong><u>http://www.nxp.com</u></strong>

For sales office addresses, please send an email to: <strong><u>salesaddresses@nxp.com</u></strong>

## 20. Contents

1 General description . . . . . . . . .

2 Features and benefits . . . .

3 Ordering information . . . . . . . . . 2

3.1 Ordering options . . . . . . . 2

4 Block diagram . . . . . . . . . . 3

5 Pinning information . . . . . .

5.1 Pinning . . . . . . . . . 4

5.2 Pin description . . . 5

6 Functional description . . . . . . . . . . . .

6.1 Device address. . . 6

6.2 Control register . . . . 6

6.2.1 <u>Control</u> register definition . . 7

6.3 RESET input . . . . . . . . 7

6.4 Power-on reset . . . 7

6.5 Voltage translation . 8

7 **Characteristics of the I**<strong><sup>2</sup></strong>**C-bus . . . . . . . . . . . . . 9**

7.1 Bit transfer . . 9

7.2 START and STOP conditions . . . . . . .

7.3 System configuration . 9

7.4 Acknowledge . 10

7.5 Bus transactions . . 11

8 **Application design-in information . . . . . . . . . 12**

9 Limiting values. . . . . . . . . . . . . . 13

**10** Thermal characteristics . . . . . . . . . . . . . . . 13

**11** Static characteristics . . . . . .

**12 Dynamic characteristics . . . . . . . . . . . . . . . . . 16**

**13** Package outline . . . . . . . . . . 18

**14 Soldering of SMD packages . . . . . . . . . . . . . . 21**

14.1 Introduction to soldering . . . . 21

14.2 Wave and reflow soldering .

14.3 Wave soldering . . . 21

14.4 Reflow soldering . . . . . 22

**15 Soldering: PCB footprints . . . . . . . . . . . . . . . . 24**

**16** Abbreviations . . . . . . . . . . . . . . 27

**17** Revision history . . . . . . . . . . . . . 27

**18** Legal information. . . . . . . . . . . 28

18.1 Data sheet status . . . 28

18.2 Definitions . . . . . . . . . . 28

18.3 Disclaimers . . . . . . . . 28

18.4 Trademarks. . . 29

**19** Contact information. . . . . . . . . . . 29

**20** Contents . . . . . . . . . . . . . . . . . . . 30

Please be aware that important notices concerning this document and the product(s) described herein, have been included in section ‘Legal information’.

**© NXP B.V. 2013.**

For more information, please visit: http://www.nxp.com

For sales office addresses, please send an email to: salesaddresses@nxp.com

**All rights reserved.**

**Date of release: 15 February 2013**

**Document identifier: PCA9548A**