# Spoken forms for circuits, logic design, differential equations and modern physics

How to say the symbols, units, abbreviations and names of four classes, so a text-to-speech voice reads them the way a person does. The test cases are in `cases_courses.json` and the grader is `grade_courses.py`.

Topics come from the course catalog and department outlines. No syllabus was used. Everything here was checked as text. No audio was checked.

## Terms

"Also common" lists other forms that instructors use. The evidence is worded hits in public lecture transcripts (MIT 6.002, 6.004, 18.03, 8.04, 8.20, 5.60 and Yale PHYS 200). Captions often show typed notation, which doesn't tell what was said, so many entries rest on common classroom usage.

### ECE 10B, circuits

| Written | Say | Also common |
|---|---|---|
| `MOSFET` | Mosfet |  |
| `NMOS` | Nmos | N channel Mosfet |
| `PMOS` | Pmos | P channel Mosfet |
| `CMOS` | Cmos |  |
| `v_GS` | v G S | v sub G S |
| `v_DS` | v D S | v sub D S |
| `V_GS` | the bias voltage V G S |  |
| `v_gs` | the small signal v g s |  |
| `V_T` | V T | V sub T |
| `V_OV` | the overdrive voltage | V O V |
| `V_th` | the thermal voltage |  |
| `i_D` | i D | i sub D |
| `I_D` | the bias drain current |  |
| `v_I` | v sub I | v I |
| `v_i` | small v i | v sub i |
| `v_O` | v out | v O |
| `v_o` | small v o | v sub o |
| `v_IN` | v in |  |
| `V_S` | V S | V sub S |
| `R_L` | R L | R sub L |
| `R_ON` | R on |  |
| `R_D` | R D | R sub D |
| `R_S` | R S | R sub S |
| `R_TH` | the Thevenin resistance | R Thevenin |
| `V_TH` | the Thevenin voltage | V Thevenin |
| `C_L` | C L | C sub L |
| `W/L` | W over L |  |
| `k'` | k prime |  |
| `K` | the constant K |  |
| `r_o` | r sub o | r o |
| `r_pi` | r sub pi | r pi |
| `g_m` | g m | g sub m |
| `λ` | lambda |  |
| `β` | beta |  |
| `τ` | tau |  |
| `π model` | the hybrid pi model |  |
| `i_D = (K/2)(v_GS - V_T)^2` | i D equals K over two, times the square of the quantity v G S minus V T. | the square of the quantity v G S minus V T; v G S minus V T, all squared |
| `i_D = K[(v_GS - V_T)v_DS - v_DS^2/2]` | i D equals K times the whole expression: the quantity v G S minus V T, times v D S, minus one half v D S squared. |  |
| `v_DS >= v_GS - V_T` | v D S is greater than or equal to v G S minus V T | is greater than or equal to; is at least |
| `v_DS < v_GS - V_T` | v D S is less than v G S minus V T |  |
| `g_m = K(V_GS - V_T) = sqrt(2 K I_D)` | g m equals K times the quantity V G S minus V T, which also equals the square root of the quantity two times K times I D. |  |
| `g_m = ∂i_D/∂v_GS at bias` | g m equals the partial of i D with respect to v G S, evaluated at the bias point. |  |
| `v_o/v_i = -g_m R_L` | v sub o over v sub i equals negative g m times R L. | negative g m times R L; minus g m times R L |
| `g_m R_S / (1 + g_m R_S)` | g m R S, divided by the quantity one plus g m R S. |  |
| `R_L \|\| R_ON` | R L in parallel with R on | R L parallel R on |
| `v_O = V_S R_ON/(R_L + R_ON)` | v sub O equals V S times the fraction R on over the quantity R L plus R on. |  |
| `x = (-1 + sqrt(1 + 2 K R_L V_S))/(K R_L)` | x equals this fraction. Top: negative one plus the square root of the whole quantity one plus two times K times R L times V S. Bottom: K R L. |  |
| `I_OUT/I_REF = (W/L)_2/(W/L)_1` | the output current over the reference current equals the width to length ratio of transistor two over that of transistor one. |  |
| `I_REF` | the reference current | I ref |
| `I_OUT` | the output current | I out |
| `M2` | transistor M two |  |
| `NAND` | nand |  |
| `NOR` | nor gate |  |
| `XOR` | exclusive or | X or |
| `V_OH` | V O H | V output high |
| `V_OL` | V O L | V output low |
| `V_IH` | V I H | V input high |
| `V_IL` | V I L | V input low |
| `NM_H` | the high noise margin |  |
| `C_L V_S^2 f` | C L times V S squared times the frequency f. | C V squared f; C L times V S squared times f |
| `tau_rise = R_L C_L` | the rise time constant equals R L times C L. |  |
| `i = C dv/dt` | i equals C times d v d t. | d v d t; d v over d t |
| `v = L di/dt` | v equals L times d i d t. | d i d t; d i over d t |
| `(1/2) C v^2` | one half C times v squared | one half C v squared; half C v squared |
| `(1/2) L i^2` | one half L times i squared | one half L i squared; half L i squared |
| `x(t) = x(∞) + [x(0+) - x(∞)] e^(-t/tau)` | x of t equals the final value, plus the quantity initial value minus final value, times e to the minus t over tau. | e to the minus t over tau; e to the negative t over tau |
| `0^+` | zero plus | just after time zero |
| `0^-` | zero minus | just before time zero |
| `x(∞)` | x at infinity | x of infinity |
| `v_C(t)` | v C of t | v sub C of t |
| `t = tau ln[(x(0+) - x(∞))/(x_1 - x(∞))]` | t equals tau times the natural log of this ratio: initial minus final, over x one minus final. | the natural log of; the log of |
| `ln` | natural log | log |
| `e^(-t/tau)` | e to the minus t over tau | e to the negative t over tau |
| `1/C = 1/C_1 + 1/C_2` | one over C equals one over C one plus one over C two. | C one; C sub one |
| `RLC` | R L C |  |
| `RC` | R C |  |
| `Thévenin` | Thevenin |  |
| `op amp` | op amp | operational amplifier |
| `A` | the open loop gain |  |
| `Aβ` | the loop gain |  |
| `A/(1 + Aβ)` | the open loop gain, divided by the quantity one plus the loop gain. |  |
| `Aβ >> 1` | the loop gain is much greater than one. |  |
| `v^+ = v^-` | v plus equals v minus | the plus input voltage equals the minus input voltage |
| `1 + R_2/R_1` | one plus the ratio R two over R one | R two over R one; R sub two over R sub one |
| `-R_2/R_1` | negative R two over R one | minus R two over R one |
| `v_O = -R_F (v_1/R_1 + v_2/R_2)` | v sub O equals negative R F times the whole sum: v one over R one, plus v two over R two. |  |
| `v_O(t) = v_O(0) - (1/RC) ∫0^t v_IN dt'` | v out of t equals the initial output, minus the fraction one over R C, times the integral of the input voltage from zero to t. |  |
| `v_O = -RC dv_IN/dt` | v out equals negative R C times the derivative of the input voltage with respect to time. |  |
| `kΩ` | kilohms | kilo ohms |
| `mW` | milliwatts |  |
| `µW` | microwatts |  |
| `fF` | femtofarads |  |
| `pF` | picofarads |  |
| `µF` | microfarads |  |
| `mH` | millihenries |  |
| `ns` | nanoseconds |  |
| `ms` | milliseconds |  |
| `mA/V^2` | milliamps per volt squared |  |
| `mS` | millisiemens |  |
| `MHz` | megahertz |  |
| `2.5×10^-4` | two point five times ten to the minus four | ten to the minus four; ten to the negative fourth |
| `10^5` | ten to the fifth | ten to the five |
| `-7.5` | negative seven point five | minus seven point five |
| `v_I = V_I + v_i` | The total input voltage equals the bias voltage plus the small signal voltage. |  |
| `v_O = A(v^+ - v^-)` | The output voltage equals the open loop gain times the difference between the plus input and the minus input. | v plus minus v minus; the difference between the plus and minus inputs |
| `i_C = β i_B` | The collector current equals beta times the base current. | i C equals beta i B; i sub C equals beta i sub B |
| `r_o = 1/(λ I_D)` | r sub o equals one over the quantity lambda times I D. |  |
| `-g_m (R_L \|\| r_o)` | negative g m, times the quantity R L in parallel with r sub o | negative g m; minus g m |
| `τ_fall = (R_L \|\| R_ON) C_L` | The fall time constant equals the quantity R L in parallel with R on, times C L. |  |
| `DC` | D C |  |
| `KCL` | K C L | Kirchhoff's current law |
| `mA` | milliamps | milliamperes |
| `mV` | millivolts |  |

Listen to these:

- 'The Mosfet acts as a switch.' Hear one word, 'moss fet', not letters.
- 'The Nmos transistor pulls the output low.' Hear 'en moss', not 'nuh moss' or 'en mohs'.
- 'The Pmos transistor pulls the output high.' Hear 'pee moss', not 'puh moss' or 'pee mohs'.
- 'A Cmos inverter has two transistors.' Hear 'see moss', not letters or 'kuh moss'.
- 'When the gate voltage goes up, i D goes up.' Hear two letters, 'eye dee', not 'idd' or 'I'd'.
- 'The output starts at V S.' Hear two letters, 'vee ess', not 'versus'.
- 'The output resistance r sub o is large.' Hear 'are sub oh'. If you take it for r zero, ask for 'output resistance'.
- 'The gain is negative g m times R L.' Hear two letters, 'jee em', not 'grams' or 'gum'.
- 'After one tau, the voltage is at sixty-three percent.' Hear 'tau' like 'now' or like 'law'. Both are right.
- 'An X or gate gives one when the inputs differ.' Hear 'eks or' as one name, with no pause after X.
- 'The current is C times d v d t.' Hear four letters, 'dee vee dee tee'.
- 'Find the Thevenin equivalent.' Hear 'TEV uh nin' or 'TAY vuh nan'. No source settles it, so follow the instructor.
- 'The load is ten kilohms.' Hear 'KILL ohms' or 'KILL oh ohms'. Both are right.
- 'The gate has about two femtofarads.' Hear 'FEM toe FAIR ads'.
- 'The transconductance is two millisiemens.' Hear 'milly SEE menz', not 'milliseconds'.
- 'Kirchhoff's current law at the minus input.' Hear 'KEER koff' or 'KIRK hoff', not 'kirch' as in church.

### ECE 15A, logic design

| Written | Say | Also common |
|---|---|---|
| `A'` | input A prime | input A bar; not input A |
| `X'` | X prime | X bar; not X |
| `(AB)''` | the double complement of the product, input A B |  |
| `ABC` | input A B C | input A and B and C |
| `AB` | input A B | input A and B |
| `ac` | input A C | input A and C |
| `AD` | input A D | input A and D |
| `CD` | C and D | C D |
| `AB'C'` | input A, B prime, C prime | input A and not B and not C |
| `a'b'` | input A prime, B prime | not input A and not B |
| `X+Y` | X or Y | X plus Y |
| `A+B+C` | input A or B or C | input A plus B plus C |
| `(XY)' = X' + Y'` | the complement of the product X Y equals X prime or Y prime | the complement of the product X Y; the quantity X Y, all prime |
| `(X+Y)' = X'Y'` | the complement of the quantity X or Y equals X prime and Y prime | the complement of the quantity X or Y; the quantity X plus Y, all prime |
| `(A+B'C)'` | the complement of the whole quantity, input A or the product B prime C |  |
| `X+YZ = (X+Y)(X+Z)` | X or the product Y Z equals the quantity X or Y, times the quantity X or Z | X plus Y Z; X or Y Z |
| `XY + XY' = X` | X Y or X Y prime equals X | X Y plus X Y prime; X Y or X Y prime |
| `X + XY = X` | X or the product X Y equals X | X plus X Y; X or X Y |
| `XY + X'Z + YZ = XY + X'Z` | X Y, or X prime Z, or Y Z, equals X Y or X prime Z | X Y plus X prime Z plus Y Z; X Y or X prime Z or Y Z |
| `X·1 = X` | X and one equals X | X times one; X and one |
| `XX' = 0` | X and X prime equals zero | X X prime; X and X prime |
| `X+X' = 1` | X or X prime equals one | X plus X prime; X or X prime |
| `X ⊕ Y` | X exclusive or Y | X X or Y |
| `A'·(B'C)'` | input A prime, times the complement of the product B prime C |  |
| `De Morgan` | De Morgan |  |
| `SOP` | sum of products | S O P |
| `POS` | product of sums | P O S |
| `NAND` | nand |  |
| `NOR` | nor |  |
| `XOR` | exclusive or | X or |
| `XNOR` | exclusive nor | X nor |
| `AND` | and gate |  |
| `OR` | or gate |  |
| `2-input` | two input |  |
| `t_pd = 5 ns` | propagation delay equals 5 nanoseconds | propagation delay; t p d |
| `1011_2` | binary one zero one one | one zero one one; one oh one one |
| `1101 0110` | binary one one zero one, zero one one zero |  |
| `10_2` | binary one zero |  |
| `001101` | zero zero one one zero one | oh oh one one oh one |
| `D6_16` | hex D six | D six in base sixteen |
| `0x3A` | hex three, digit A | hex three A; three A hex |
| `FF` | hex F F |  |
| `57_8` | octal five seven | five seven in base eight |
| `N_r` | N in base r |  |
| `BCD` | B C D | binary coded decimal |
| `excess-3` | excess three |  |
| `8421 code` | eight four two one code |  |
| `Gray code order 00, 01, 11, 10` | zero zero, zero one, one one, one zero |  |
| `MSB` | most significant bit | high order bit |
| `LSB` | least significant bit | low order bit |
| `2^k` | two to the k | two to the k power |
| `2^{n-1}-1` | one less than two to the quantity n minus one | two to the n minus one, minus one; two to the n minus one power, minus one |
| `-2^{n-1}` | negative of two to the quantity n minus one | negative two to the n minus one; minus two to the n minus one |
| `2's complement` | two's complement |  |
| `1's complement` | one's complement |  |
| `-13 = 110011` | negative thirteen is one one zero zero one one | negative thirteen; minus thirteen |
| `0101 + 1000 + 1 = 1110` | zero one zero one, plus one zero zero zero, plus one, equals one one one zero |  |
| `C_in` | carry in | C in |
| `C_out` | carry out | C out |
| `C_{i+1}` | the carry into stage i plus one | C sub i plus one; C i plus one |
| `G_i = X_i Y_i` | G sub i equals X sub i and Y sub i | G sub i; G i |
| `P_i = X_i ⊕ Y_i` | P sub i equals X sub i exclusive or Y sub i | P sub i; P i |
| `S = X⊕Y⊕C_in` | S equals X exclusive or Y, exclusive or carry in |  |
| `X_s, Y_s, S_s` | the sign bits of X, Y and S | the sign bit of X; X sub s |
| `F = Σm(3,5,6,7)` | F equals the sum of minterms three, five, six and seven | the sum of minterms three, five, six, seven; sigma m of three, five, six, seven |
| `F = ∏M(0,1,2,4)` | F equals the product of maxterms zero, one, two and four | the product of maxterms zero, one, two, four; pi M of zero, one, two, four |
| `d(0,2,5)` | don't cares at zero, two and five |  |
| `m_i` | minterm i | m sub i |
| `M_i = m_i'` | maxterm i equals the complement of minterm i | maxterm i; big M sub i |
| `m_10` | minterm ten | m ten |
| `K-map` | K map | Karnaugh map |
| `Karnaugh` | Karnaugh | Karnaugh map; K map |
| `Quine-McCluskey` | Quine McCluskey |  |
| `prime implicant` | prime implicant |  |
| `EPI` | essential prime implicant |  |
| `4x4` | four by four |  |
| `MUX` | multiplexer | mux |
| `4-to-1 MUX` | four to one multiplexer | four to one mux |
| `3-to-8 decoder` | three to eight decoder |  |
| `I_0, I_1, I_2, I_3` | data input zero, one, two and three | I zero; I sub zero |
| `Z = A'B'I_0 + A'BI_1` | Z equals input A prime, B prime, I sub zero, or input A prime, B, I sub one |  |
| `F = A' F(0,B) + A F(1,B)` | F equals input A prime times F with input A set to zero, plus input A times F with input A set to one |  |
| `F(A,B,C,D)` | F of input A, B, C and D |  |
| `ROM` | rom | read only memory |
| `2^n × m ROM` | two to the n words of m bits each | two to the n by m rom; two to the n words of m bits |
| `PLA` | programmable logic array | P L A |
| `PAL` | programmable array logic | pal |
| `FPGA` | F P G A | field programmable gate array |
| `VHDL` | V H D L |  |
| `hi-Z` | high impedance | high Z |
| `SR latch` | S R latch | set reset latch |
| `JK flip-flop` | J K flip flop |  |
| `FF` | flip flop | register |
| `Q+` | Q next | Q plus |
| `Q+ = JQ' + K'Q` | Q next equals J and Q prime, or K prime and Q |  |
| `Q+ = S + R'Q` | Q next equals S, or R prime and Q |  |
| `Q+ = T ⊕ Q` | Q next equals T exclusive or Q | T exclusive or Q; T X or Q |
| `Q̄` | Q bar | Q prime |
| `FSM` | finite state machine | F S M |
| `Mealy machine` | Mealy machine |  |
| `Moore machine` | Moore machine |  |
| `S_0` | state S zero | S zero; S sub zero |
| `D_A, D_B` | the D input of flip flop A, the D input of flip flop B | the D input of flip flop A; D sub A |
| `CLK` | clock |  |
| `NOT` | inverter | not gate |
| `1s and 0s` | ones and zeros |  |
| `X in a K-map cell` | don't care | X |
| `4-bit adder` | four bit adder |  |
| `A = 1, B = 0` | input A equals one, B equals zero | input A equals one; input A is one |
| `AB = 01` | input A is zero and B is one | input A B equals zero one |
| `X(Y+Z) = XY + XZ` | X times the quantity Y or Z equals X Y or X Z | X times the quantity Y plus Z; X and the quantity Y or Z |
| `(A+B)C + D` | the quantity input A or B, times C, or D |  |
| `BC'` | B and C prime | B C prime; B and not C |
| `((AB)'(CD)')'` | the nand of two terms, input A nand B, and C nand D |  |

Listen to these:

- 'Input A prime is one when input A is zero.' Hear the letter name 'ay' both times, never 'uh'.
- 'The last group is input A B C.' Hear three letter names, 'ay bee see', in one go.
- 'The last term is variable a c.' Then: 'The last term is input A C.' Hear 'ay see' in both. If the first gives 'uh see', only the capital works.
- 'The sum term is input A or B or C.' Hear 'ay or bee or see'.
- 'De Morgan's law turns a product into a sum.' Hear 'duh MOR gun', not 'dee' or 'day'.
- 'A nand gate outputs zero only when both inputs are one.' Hear one word that rhymes with 'hand'.
- 'Use an X or gate here.' Hear 'ex or gate' as one name, without a pause after X.
- 'An X nor gate checks if two bits are equal.' Hear 'ex nor gate' as one name.
- 'Fifty eight is hex three A.' Then: 'Fifty eight is hex three, digit A.' Hear 'three ay' in both. If the first is right, use it, since it is what people say.
- 'Minterm five is next to minterm seven.' Hear 'MIN term', not 'minute term'.
- 'Draw a Karnaugh map.' Hear 'CAR no' or 'CAR naw', with no hard g at the end. If it is wrong, 'K map' avoids it.
- 'The Quine McCluskey method finds every prime implicant.' Hear 'kwine muh CLUS key', not 'keen'.
- 'A prime implicant is a group you can't make bigger.' Hear 'uh prime IM pli cant'. Here 'a' is the normal article.
- 'Use a mux to pick one input.' Hear 'mucks', one syllable, not three letters.
- 'A rom can store any truth table.' Hear a word that rhymes with 'mom', not 'roam'.
- 'In a Mealy machine the output depends on the input too.' Hear 'MEE lee', two syllables, not 'melly' or 'may ally'.
- 'A Moore machine has fewer inputs to its output logic.' Hear 'more machine' or 'moor machine'. Both are normal, but check that you can tell it from the word 'more'.
- 'Find the D input of flip flop A.' Hear 'flip flop ay' at the end, never 'uh'.

### MATH 4B, differential equations

| Written | Say | Also common |
|---|---|---|
| `y'` | y prime |  |
| `dy/dt` | d y d t | d y over d t |
| `\partial f/\partial y` | the partial of f with respect to y | partial f partial y |
| `y(0) = 1` | y of zero equals one |  |
| `y'(0) = 3` | y prime of zero equals three |  |
| `y(t_0) = y_0` | y of t naught equals y naught | y of t zero equals y zero |
| `(t_0, y_0)` | the point t naught, y naught | the point t zero, y zero |
| `y' = f(t, y)` | y prime equals f of t and y | f of t, y; f of t and y |
| `y' + p(t)y = g(t)` | y prime plus p of t times y equals g of t |  |
| `\mu(t)` | mu of t |  |
| `\mu = e^{\int p(t)\,dt}` | mu equals e to the integral of p of t, d t |  |
| `(\mu y)'` | the derivative of the product mu times y | the derivative of mu times y; mu times y, all prime |
| `e^{rt}` | e to the r t |  |
| `e^{-2t}` | e to the negative two t | e to the minus two t |
| `(t^3y)' = 5t^4` | the derivative of the product t cubed times y equals five t to the fourth |  |
| `y' + \frac{3}{t}y = 5t` | y prime plus three over t, times y, equals five t |  |
| `\ln t` | natural log of t | log of t |
| `t = \ln 2/0.03` | t equals the natural log of two, divided by zero point zero three |  |
| `\int dy/h(y) = \int f(t)\,dt` | the integral of d y over h of y equals the integral of f of t, d t |  |
| `y' = 3y^{2/3}` | y prime equals three y to the two thirds |  |
| `\tan^{-1} y` | inverse tangent of y | arc tangent of y |
| `y' = y(1 - y/4)` | y prime equals y times the quantity one minus y over four |  |
| `y = 1/(4 - t^2)` | y equals one over the quantity four minus t squared |  |
| `-2 < t < 2` | t is between negative two and two |  |
| `T' = -k(T - T_s)` | T prime equals negative k times the quantity T minus the surrounding temperature | negative k times; minus k times |
| `T = T_s + (T_0 - T_s)e^{-kt}` | T equals T sub s, plus the quantity T naught minus T sub s, times e to the negative k t | e to the negative k t; e to the minus k t |
| `Q' = 0.6 - 0.03Q` | Q prime equals zero point six minus zero point zero three Q |  |
| `conc. in` | concentration in |  |
| `3 gal/min` | three gallons per minute |  |
| `0.2 lb/gal` | zero point two pounds per gallon |  |
| `9.8 m/s^2` | nine point eight meters per second squared |  |
| `k = 50 N/m` | k equals fifty newtons per meter |  |
| `\gamma = 12 N·s/m` | gamma equals twelve newton seconds per meter |  |
| `autonomous equation y' = f(y)` | autonomous equation, y prime equals f of y |  |
| `Euler's method` | Euler's method |  |
| `y_{n+1} = y_n + h f(t_n, y_n)` | y sub n plus one equals y sub n, plus h times f of t sub n and y sub n | y n plus one; y sub n plus one |
| `h = 0.5` | step size h equals zero point five |  |
| `Runge-Kutta (RK4)` | Runge Kutta, fourth order | Runge Kutta; R K four |
| `y''` | y double prime |  |
| `y''' - y' = 0` | y triple prime minus y prime equals zero |  |
| `ay'' + by' + cy = 0` | coefficient a times y double prime, plus b y prime, plus c y, equals zero |  |
| `ar^2 + br + c = 0` | coefficient a times r squared, plus b r, plus c, equals zero |  |
| `r_1 \ne r_2` | r one is not equal to r two | r one; r sub one |
| `y = c_1 e^{r_1 t} + c_2 e^{r_2 t}` | y equals c one times e to the r one t, plus c two times e to the r two t | c one; c sub one |
| `(c_1 + c_2 t)e^{rt}` | the quantity c one plus c two t, times e to the r t |  |
| `r = \lambda \pm i\mu` | r equals lambda plus or minus i mu |  |
| `e^{\lambda t}(c_1\cos\mu t + c_2\sin\mu t)` | e to the lambda t, times the quantity c one cosine mu t plus c two sine mu t | cosine mu t; cosine of mu t |
| `e^{i\mu t} = \cos\mu t + i\sin\mu t` | e to the i mu t equals cosine mu t plus i sine mu t | cosine mu t; cosine of mu t |
| `A\cos 2t + B\sin 2t` | coefficient A times cosine of two t, plus B times sine of two t | cosine two t; cosine of two t |
| `r = -1 \pm 2i` | r equals negative one plus or minus two i | r equals minus one plus or minus two i |
| `Wronskian` | Wronskian |  |
| `W = y_1 y_2' - y_1' y_2` | W equals y one times y two prime, minus y one prime times y two |  |
| `W \ne 0` | the Wronskian is not zero |  |
| `Cauchy-Euler equation` | Cauchy Euler equation | Euler equation |
| `t^2 y'' + \alpha t y' + \beta y = 0` | t squared y double prime, plus alpha t y prime, plus beta y, equals zero |  |
| `y = t^r` | y equals t to the r |  |
| `nonhomogeneous` | nonhomogeneous | inhomogeneous |
| `Y = Ate^{2t}` | capital Y equals coefficient A times t times e to the two t |  |
| `Y(t)` | capital Y of t |  |
| `At^2 + Bt + C` | coefficient A times t squared, plus B t, plus C |  |
| `Y = -y_1\int y_2 g/W\,dt + y_2\int y_1 g/W\,dt` | capital Y equals negative y one times the integral of y two g over W, d t, plus y two times the integral of y one g over W, d t |  |
| `y'' + y = \sec t` | y double prime plus y equals secant t | secant t; secant of t |
| `y = y_c + y_p` | y equals y sub c plus y sub p | y sub c plus y sub p; the complementary solution plus the particular solution |
| `mu'' + \gamma u' + ku = F(t)` | m u double prime, plus gamma u prime, plus k u, equals F of t |  |
| `\omega_0 = \sqrt{k/m}` | omega naught equals the square root of k over m | omega naught; omega zero |
| `\gamma = 2\sqrt{km}` | gamma equals two times the square root of k times m |  |
| `T = 2\pi/\omega_0` | T equals two pi over omega naught | omega naught; omega zero |
| `u = R\cos(\omega_0 t - \delta)` | u equals R times cosine of the quantity omega naught t minus delta | cosine of omega naught t minus delta; cosine omega naught t minus delta |
| `\tan\delta = B/A` | tangent of delta equals B over coefficient A | tangent of delta; tan delta |
| `F_0/(m\|\omega_0^2 - \omega^2\|)` | F naught over the quantity m times the absolute value of omega naught squared minus omega squared | omega naught squared; omega zero squared |
| `4 rad/s` | four radians per second |  |
| `y'' + \lambda y = 0, y(0) = y(L) = 0` | y double prime plus lambda y equals zero, with y of zero equals zero and y of L equals zero |  |
| `\lambda_n = (n\pi/L)^2` | lambda sub n equals the quantity n pi over L, all squared | lambda n; lambda sub n |
| `y_n = \sin(n\pi x/L)` | y sub n equals sine of the quantity n pi x over L | y n; y sub n |
| `\sin\sqrt{\lambda}L = 0` | the sine of the quantity L times the square root of lambda equals zero |  |
| `\mathbf{x}' = A\mathbf{x}` | x prime equals matrix A times x | A x; A times x |
| `x_1' = x_2` | x one prime equals x two | x one prime; x sub one prime |
| `2\times 2 matrix` | two by two matrix |  |
| `\begin{pmatrix}0&1\\-25&-6\end{pmatrix}` | the two by two matrix with first row zero, one, and second row negative twenty five, negative six |  |
| `(1, -1)^T` | the column vector with entries one and negative one |  |
| `(A - rI)\boldsymbol\xi = 0` | the quantity matrix A minus r times the identity, times the vector xi, equals zero | matrix A minus r I; matrix A minus r times the identity |
| `\det(A - rI) = 0` | the determinant of the quantity matrix A minus r times the identity equals zero | matrix A minus r I; matrix A minus r times the identity |
| `r^2 - (\operatorname{tr}A)r + \det A = 0` | r squared, minus the trace of matrix A times r, plus the determinant of matrix A, equals zero |  |
| `\boldsymbol\xi` | xi |  |
| `\xi_1 = 2i\,\xi_2` | xi one equals two i times xi two | xi one; xi sub one |
| `(A - 3I)\boldsymbol\eta = \boldsymbol\xi` | the quantity matrix A minus three times the identity, times eta, equals xi |  |
| `(\boldsymbol\xi t + \boldsymbol\eta)e^{3t}` | the quantity xi t plus eta, times e to the three t |  |
| `x = c_1\xi_1 e^{r_1 t} + c_2\xi_2 e^{r_2 t}` | x equals c one times xi one times e to the r one t, plus c two times xi two times e to the r two t |  |
| `\Psi` | the fundamental matrix, capital psi |  |
| `x_p = \Psi\int\Psi^{-1}g\,dt` | x sub p equals capital psi times the integral of capital psi inverse times g, d t |  |
| `eigenvalue, eigenvector` | eigenvalue and eigenvector |  |
| `(2, 2)` | the point two, two |  |
| `ODE` | O D E | ordinary differential equation |
| `IVP` | I V P | initial value problem |
| `BVP` | B V P | boundary value problem |
| `LHS = RHS` | the left hand side equals the right hand side | right hand side; right side |
| `Boyce, DiPrima and Meade` | Boyce, DiPrima and Meade |  |
| `d^2y/dt^2` | d squared y d t squared | d squared y over d t squared |
| `y^{(4)} + y = 0` | the fourth derivative of y, plus y, equals zero |  |
| `y = v(t)y_1(t)` | y equals v of t times y one of t |  |
| `b^2 - 4ac` | b squared minus four times coefficient a times c |  |
| `\lim_{t\to\infty} y(t) = 0` | the limit of y of t as t goes to infinity is zero | goes to infinity; approaches infinity |
| `\ln\|y\|` | the natural log of the absolute value of y | natural log of the absolute value of y; log of the absolute value of y |
| `\cosh\mu x,\ \sinh\mu x` | hyperbolic cosine of mu x and hyperbolic sine of mu x | hyperbolic sine; sinh as one word, like cinch |
| `\mathbf{x}^{(1)}(t)` | the first solution vector, x one of t |  |
| `\mathcal{L}\{f(t)\} = F(s)` | the Laplace transform of f of t equals capital F of s |  |
| `\int_0^\infty e^{-st} f(t)\,dt` | the integral from zero to infinity of e to the negative s t times f of t, d t | e to the minus s t; e to the negative s t |
| `\mathcal{L}\{e^{at}\} = \frac{1}{s-a}` | the Laplace transform of e to the constant a times t equals one over the quantity s minus constant a |  |
| `\mathcal{L}\{y''\} = s^2Y(s) - s\,y(0) - y'(0)` | s squared times capital Y of s, minus s times y of zero, minus y prime of zero |  |
| `\mathcal{L}^{-1}\{F(s)\}` | the inverse Laplace transform of capital F of s |  |
| `u_c(t) = u(t - c)` | u sub c of t | u of t minus c |

Listen to these:

- "The rate of change is d y d t." Hear four letters, "dee why dee tee", not "die" or a pause that splits it.
- "Multiply both sides by mu of t." Hear "mew of tee", not "moo" or "M U".
- "Euler's method takes small steps." Hear "OY-ler", not "YOO-ler".
- "Fourth order Runge Kutta uses four slopes." Hear "RUNG-uh KUT-tuh", with the u of "put", not "runj".
- "Coefficient a times y double prime, plus b y prime, plus c y, equals zero." Hear the letter "ay" after coefficient, not "uh".
- "Try coefficient A times cosine of two t, plus B times sine of two t." Hear the letter "ay" after coefficient, and "cosine", not "cause".
- "The Wronskian is not zero, so the solutions are independent." Hear "RON-skee-un" or "VRON-skee-un"; both are fine.
- "This is a Cauchy Euler equation." Hear "koh-SHEE OY-ler", not "COW-chee YOO-ler".
- "This equation is nonhomogeneous." Hear "non-hoh-muh-JEE-nee-us", five syllables after non, not "huh-MOJ-uh-nus".
- "The system is x prime equals matrix A times x." Hear the letter "ay" after matrix, not "uh".
- "Call the eigenvector xi." Hear "zigh", "k-sigh" or "k-see"; instructors use all three. Wrong: "X I", "eleven" or "she".
- "Solve for the generalized eigenvector eta." Hear "AY-tuh" or "EE-tuh", not "E T A".
- "The fundamental matrix is capital psi of t." Hear "sigh", not "P S I" or "pounds per square inch".
- "Each eigenvalue has an eigenvector." Hear "EYE-gun", not "EE-jen".
- "The book is by Boyce, DiPrima and Meade." Hear "dee-PREE-muh" and "meed".
- "The discriminant is b squared minus four times coefficient a times c." Then try "b squared minus four a c", which is what instructors say, and check if the "a" sounds like "ay".
- "The Laplace transform of f of t is capital F of s." Hear "luh-PLAHSS", not "lay-place".
- "One over the quantity s minus constant a." Hear the letter "ay" at the end, not "uh".

### PHYS 7D, thermal and modern physics

| Written | Say | Also common |
|---|---|---|
| `\Delta L = \alpha L_0 \Delta T` | delta L equals alpha times L naught times delta T | L naught; L zero |
| `\beta = 3\alpha` | beta equals three alpha |  |
| `Q = mc\,\Delta T` | Q equals m c delta T |  |
| `Q = \pm mL` | Q equals plus or minus m times L | plus or minus; plus minus |
| `L_f` | L sub f |  |
| `J/(kg\cdot K)` | joules per kilogram kelvin | joules per kilogram per kelvin |
| `c = 4190 J/kg K` | c equals 4190 joules per kilogram kelvin |  |
| `L_f = 3.34\times10^5 J/kg` | L sub f equals 3.34 times ten to the fifth joules per kilogram | ten to the fifth; ten to the five |
| `10.0\ ^\circ\text{C}` | 10.0 degrees Celsius |  |
| `300 K` | 300 kelvin | 300 degrees kelvin |
| `H = dQ/dt` | H equals d Q over d t | d Q d t; d Q over d t |
| `H = kA\frac{T_H - T_C}{\ell}` | H equals k times area times the quantity T hot minus T cold, all over the length | T hot minus T cold; T sub H minus T sub C |
| `T_H, T_C` | T hot and T cold | T sub H and T sub C |
| `\ell/(kA)` | length over the quantity k times area |  |
| `H = Ae\sigma T^4` | H equals area times emissivity times sigma times T to the fourth |  |
| `\sum Q = 0` | the sum of Q equals zero |  |
| `pV = nRT` | p V equals n R T |  |
| `pV = NkT` | p V equals capital N k T | p V equals N k T |
| `k = 1.381\times10^{-23} J/K` | k equals 1.381 times ten to the minus twenty three joules per kelvin | ten to the minus twenty three; ten to the negative twenty third |
| `R = 8.314 J/(mol K)` | R equals 8.314 joules per mole kelvin | joules per mole kelvin; joules per mole per kelvin |
| `\tfrac12 m\langle v^2\rangle = \tfrac32 kT` | one half m times the average of v squared equals three halves k T | three halves k T; three over two k T |
| `kT` | k T | k sub B T |
| `v_{rms}` | v r m s | the root mean square speed |
| `v_{rms} = \sqrt{3RT/M}` | v r m s equals the square root of the quantity three R T over M |  |
| `517 m/s` | 517 meters per second |  |
| `\tfrac12 kT` | one half k T |  |
| `C_V` | C sub V | C V |
| `C_p` | C sub p | C p |
| `C_p = C_V + R` | C sub p equals C sub V plus R | C p equals C V plus R |
| `\gamma = C_p/C_V` | gamma equals C sub p over C sub V |  |
| `\tfrac52 R` | five halves R | five over two R |
| `\Delta U = nC_V\Delta T` | delta U equals n C sub V delta T |  |
| `\Delta U = Q - W` | delta U equals Q minus W |  |
| `W = \int_{V_1}^{V_2} p\,dV` | W equals the integral from V one to V two of p d V |  |
| `pV^\gamma` | p times V to the gamma |  |
| `TV^{\gamma-1}` | T times V to the power gamma minus one | T V to the gamma minus one; T V to the power gamma minus one |
| `1 atm` | 1 atmosphere |  |
| `kPa` | kilopascals |  |
| `isochoric` | isochoric |  |
| `e = 1 - \|Q_C\|/\|Q_H\|` | efficiency equals one minus the magnitude of Q cold over the magnitude of Q hot | Q cold over Q hot; Q sub C over Q sub H |
| `e_{Carnot} = 1 - T_C/T_H` | the Carnot efficiency equals one minus T cold over T hot | T cold over T hot; T sub C over T sub H |
| `Carnot` | Carnot |  |
| `K = \|Q_C\|/\|W\|` | coefficient of performance equals the magnitude of Q cold over the magnitude of W |  |
| `e = 1 - 1/r^{\gamma-1}` | efficiency equals one minus one over r to the power gamma minus one |  |
| `\Delta S = \int dQ/T` | delta S equals the integral of d Q over T |  |
| `J/K` | joules per kelvin |  |
| `S = k\ln w` | S equals k times the natural log of w | k log w; k times the natural log of w |
| `\Delta S \ge 0` | delta S is greater than or equal to zero |  |
| `S'` | S prime |  |
| `x', t'` | x prime and t prime |  |
| `0.6c` | 0.6 times the speed of light | point six c |
| `\gamma = 1/\sqrt{1 - v^2/c^2}` | gamma equals one over the square root of the quantity one minus v squared over c squared | one over the square root of one minus v squared over c squared; one over root one minus v squared over c squared |
| `x' = \gamma(x - ut)` | x prime equals gamma times the quantity x minus u t |  |
| `v' = (v-u)/(1-uv/c^2)` | v prime equals the quantity v minus u, over the quantity one minus u v over c squared |  |
| `\Delta t = \gamma\Delta t_0` | delta t equals gamma times delta t naught | delta t naught; delta t zero |
| `l = l_0/\gamma` | length equals proper length over gamma | L naught; L zero |
| `E = mc^2` | E equals m c squared |  |
| `E = pc` | E equals p c |  |
| `E^2 = (mc^2)^2 + (pc)^2` | E squared equals p squared c squared plus m squared c to the fourth | p squared c squared plus m squared c to the fourth; p c quantity squared plus m c squared quantity squared |
| `1.511 MeV` | 1.511 mega electron volts | M E V; mega electron volts |
| `0.511 MeV/c^2` | 0.511 mega electron volts over c squared | M E V over c squared; M E V per c squared |
| `\gamma = 1.511/0.511 = 2.957` | gamma equals 1.511 divided by 0.511, which is 2.957 | 1.511 over 0.511; 1.511 divided by 0.511 |
| `ly` | light years |  |
| `E = hf = hc/\lambda` | E equals h f, which equals h c over lambda | E equals h f; E equals h nu |
| `h = 6.626\times10^{-34} J\cdot s` | h equals 6.626 times ten to the minus thirty four joule seconds | ten to the minus thirty four; ten to the negative thirty fourth |
| `\hbar` | h bar |  |
| `\phi = 2.7 eV` | phi equals 2.7 electron volts |  |
| `eV_0 = hf - \phi` | e times V naught equals h f minus phi | V naught; V zero |
| `E = h\nu` | E equals h nu | h nu; h f |
| `\lambda' - \lambda = \frac{h}{mc}(1-\cos\phi)` | lambda prime minus lambda equals h over m c, times the quantity one minus cosine phi |  |
| `nm` | nanometers |  |
| `de Broglie` | de Broglie |  |
| `\lambda = h/p` | lambda equals h over p |  |
| `\Delta x\,\Delta p_x \ge \hbar/2` | delta x times delta p sub x is greater than or equal to h bar over two | delta x delta p; delta x times delta p |
| `Schrödinger` | Schrodinger |  |
| `\psi(x)` | psi of x |  |
| `\Psi(x,t)` | capital psi of x and t | psi of x and t |
| `\|\psi(x)\|^2` | the magnitude of psi of x, squared | the norm squared of psi; psi squared |
| `-\frac{\hbar^2}{2m}\psi'' + U\psi = E\psi` | minus h bar squared over two m, times psi double prime, plus U psi, equals E psi | psi double prime; psi prime prime |
| `d^2\psi/dx^2` | d squared psi over d x squared | d squared psi d x squared |
| `E_n = \frac{n^2h^2}{8mL^2}` | E sub n equals n squared h squared over the quantity eight m L squared | E sub n; E n |
| `\psi_n = \sqrt{2/L}\sin(n\pi x/L)` | psi sub n equals the square root of two over L, times sine of n pi x over L | the square root of two over L; root two over L |
| `T \approx G e^{-2\kappa L}` | T is approximately G times e to the minus two kappa L | e to the minus; e to the negative |
| `E_n = (n+\tfrac12)\hbar\omega` | E sub n equals h bar omega times the quantity n plus one half | h bar omega times n plus one half; n plus one half h bar omega |
| `E_n = -13.6 eV/n^2` | E sub n equals minus 13.6 electron volts over n squared | minus 13.6; negative 13.6 |
| `n=2` | n equals two |  |
| `m_l` | m sub l | m l |
| `m_s = \pm\tfrac12` | m sub s equals plus or minus one half | m sub s; m s |
| `2n^2` | two n squared |  |
| `1s^2 2p^6` | one s two, two p six | one s squared, two p six |
| `L = \sqrt{l(l+1)}\hbar` | L equals the square root of the quantity l times l plus one, times h bar | l l plus one; l times l plus one |
| `a_0` | the Bohr radius |  |
| `e^{-r/a_0}` | e to the minus r over the Bohr radius | e to the minus r; e to the negative r |
| `Zeeman` | Zeeman |  |
| `Lyman, Balmer` | Lyman and Balmer |  |
| `A (in H = kA dT/dx)` | area |  |
| `E = hc/\lambda, hc = 1240 eV\cdot nm` | h c equals twelve forty electron volt nanometers | twelve forty; one thousand two hundred forty |
| `K_{max} = hf - \phi` | the maximum kinetic energy equals h f minus phi | K max; the maximum kinetic energy |
| `t' = \gamma(t - ux/c^2)` | t prime equals gamma times the quantity t minus u x over c squared |  |
| `K = (\gamma-1)mc^2` | K equals the quantity gamma minus one, times m c squared |  |
| `\lambda_{max}T = 2.90\times10^{-3} m\cdot K` | the peak wavelength times the temperature equals 2.90 times ten to the minus three meter kelvin | ten to the minus three; ten to the negative third |
| `\int\|\psi\|^2 dx = 1` | the integral of the magnitude of psi, squared, d x, equals one | the integral of the norm squared of psi; the integral of psi squared |
| `\psi(x) = A\sin kx` | psi of x equals the constant A times sine of k x |  |
| `U = -\frac{e^2}{4\pi\epsilon_0 r}` | U equals minus e squared over the quantity four pi epsilon naught r | epsilon naught; epsilon zero |
| `L_z = m_l\hbar` | L sub z equals m sub l times h bar | L z; L sub z |
| `lead (Pb)` | a block of lead |  |

Listen to these:

- "This isochoric process keeps the volume constant." Hear: eye-suh-KOR-ik, with a k sound, not the ch of church.
- "The Carnot engine is the most efficient one." Hear: car-NO, no t at the end.
- "The work function phi equals 2.7 electron volts." Hear: 'fye' or 'fee', both are used in class, and not the letters P H I.
- "The photon energy equals h nu." Hear: aitch 'new', not the letters N U and not 'h v'.
- "The de Broglie wavelength equals h over p." Hear: duh BROY or duh BROH-lee; 'BROH-glee' with a hard g is in dictionaries too, so follow the instructor.
- "Solve the Schrodinger equation for a particle in a box." Hear: SHROH-ding-er or SHRAY-ding-er, with a hard g after ng, not 'shrod-in-jer'.
- "The wave function is psi of x." Hear: 'sigh of x' (or 'psigh'), not the letters P S I and not 'pounds per square inch'.
- "The Zeeman effect splits the energy levels." Hear: ZAY-mahn or ZAY-mun; many voices say ZEE-mun, which people still understand.
- "The Lyman series is ultraviolet, and the Balmer series is visible." Hear: LYE-mun and BAHL-mer, not 'LIM-un'.
- "Wien's law gives the peak wavelength." Hear: VEENZ law (some teachers say WEENZ), not 'wine'.
- "Here the constant A equals the square root of two over L." Hear: the letter name 'ay', not 'uh'.
- "The specific heat of lead is much lower than that of water." Hear: 'led', not 'leed'.
