import Std

/- Finite witnesses for the two signed prefixes. The word check adapts the
   earlier RingPeriod literal walk (ring-period/TwistTest.lean at
   9b8e796d04fff4a70aee806d6f8d74b2f134db36). Coefficients here have
   192 bits plus a guard bit. Column one is the lowest coefficient. -/
namespace FiniteSlots
set_option maxRecDepth 8000
set_option maxHeartbeats 6000000

abbrev Matrix := List (List Int)
def add (a b : Matrix) (k : Int) : Matrix :=
  a.zipWith (fun u v => u.zipWith (fun x y => x + k * y) v) b

def negativeBase : Matrix := [
  [1, -3, 0, 0, -1, -2, 5, -4, -4, 5, -1],
  [-2, 3, 0, 0, 1, 2, -5, 4, 5, -4, 1],
  [-7, 7, -1, 0, 8, 7, -16, 16, 15, -15, 1],
  [7, -8, 1, 0, -8, -7, 16, -15, -15, 15, 0],
  [0, 0, -1, 0, 0, 0, 1, 0, 0, 0, 0],
  [-1, 3, 0, -1, 1, 2, -4, 4, 4, -5, 1],
  [0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0],
  [-2, 4, 0, -1, 1, 2, -4, 3, 5, -4, 0],
  [2, -3, 0, 1, -2, -2, 4, -4, -4, 5, -1],
  [2, -3, 0, 1, -1, -3, 4, -3, -5, 4, 0],
  [0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0],
  [2, -3, -1, 1, -1, -2, 5, -4, -5, 4, -1],
  [9, -11, 1, 1, -9, -9, 20, -19, -20, 19, -1],
  [-9, 11, -1, -1, 10, 9, -20, 19, 19, -20, 1],
  [-2, 3, 1, -1, 1, 3, -5, 3, 5, -4, 0],
  [-130, 77, 8, 16, 70, 63, -103, 118, 103, -110, 22],
  [-139, 88, 7, 14, 80, 72, -122, 137, 122, -130, 23],
  [73, -149, 30, 16, -50, -36, 140, -131, -110, 139, -8],
  [62, -135, 30, 14, -40, -24, 115, -109, -85, 116, -7],
  [15, 0, -194, 30, 30, 15, 0, 15, 0, 15, 0]]

def negativeStep : Matrix := [
  [-60, 120, -30, 0, 75, 75, -180, 165, 195, -195, 15],
  [60, -120, 30, 0, -75, -75, 180, -165, -195, 195, -15],
  [60, -120, 30, 0, -75, -75, 180, -165, -195, 195, -15],
  [-60, 120, -30, 0, 75, 75, -180, 165, 195, -195, 15],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [60, -120, 30, 0, -75, -75, 180, -165, -195, 195, -15],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [60, -120, 30, 0, -75, -75, 180, -165, -195, 195, -15],
  [-60, 120, -30, 0, 75, 75, -180, 165, 195, -195, 15],
  [-60, 120, -30, 0, 75, 75, -180, 165, 195, -195, 15],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [-60, 120, -30, 0, 75, 75, -180, 165, 195, -195, 15],
  [-120, 240, -60, 0, 150, 150, -360, 330, 390, -390, 30],
  [120, -240, 60, 0, -150, -150, 360, -330, -390, 390, -30],
  [60, -120, 30, 0, -75, -75, 180, -165, -195, 195, -15],
  [390, 120, -30, 0, -150, 75, -180, 165, -30, -420, 15],
  [510, -120, 30, 0, -300, -75, 180, -165, -420, -30, -15],
  [360, -270, 180, 0, -450, -675, 1080, -1215, -1170, 1170, -315],
  [540, -630, 270, 0, -675, -900, 1620, -1710, -1755, 1755, -360],
  [-900, 1800, 450, -450, 1125, 1125, -3150, 2475, 2925, -2925, 225]]

def positiveBase : Matrix := [
  [-3, 1, 0, 0, 3, 2, -3, 4, 4, -3, -1],
  [2, -1, 0, 0, -3, -2, 3, -4, -3, 4, 1],
  [9, -9, -1, 0, -8, -9, 16, -16, -17, 17, 1],
  [-9, 8, 1, 0, 8, 9, -16, 17, 17, -17, 0],
  [0, 0, -1, 0, 0, 0, 1, 0, 0, 0, 0],
  [3, -1, 0, -1, -3, -2, 4, -4, -4, 3, 1],
  [0, 0, 1, -1, 0, 0, 0, 0, 0, 0, 0],
  [2, 0, 0, -1, -3, -2, 4, -5, -3, 4, 0],
  [-2, 1, 0, 1, 2, 2, -4, 4, 4, -3, -1],
  [-2, 1, 0, 1, 3, 1, -4, 5, 3, -4, 0],
  [0, 0, 0, 1, 0, 0, -1, 0, 0, 0, 0],
  [-2, 1, -1, 1, 3, 2, -3, 4, 3, -4, -1],
  [-11, 9, 1, 1, 11, 11, -20, 21, 20, -21, -1],
  [11, -9, -1, -1, -10, -11, 20, -21, -21, 20, 1],
  [2, -1, 1, -1, -3, -1, 3, -5, -3, 4, 0],
  [10, -33, 8, 16, -70, -47, 117, -102, -117, 110, 22],
  [21, -42, 7, 14, -80, -58, 138, -123, -138, 130, 23],
  [-59, 13, 30, 16, 82, 66, -124, 133, 154, -125, -8],
  [-46, 3, 30, 14, 68, 54, -101, 107, 131, -100, -7],
  [15, 0, -134, -30, 30, 15, 0, 15, 0, 15, 0]]

def positiveStep : Matrix := [
  [120, -60, -30, 0, -105, -105, 180, -195, -165, 165, 15],
  [-120, 60, 30, 0, 105, 105, -180, 195, 165, -165, -15],
  [-120, 60, 30, 0, 105, 105, -180, 195, 165, -165, -15],
  [120, -60, -30, 0, -105, -105, 180, -195, -165, 165, 15],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [-120, 60, 30, 0, 105, 105, -180, 195, 165, -165, -15],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [-120, 60, 30, 0, 105, 105, -180, 195, 165, -165, -15],
  [120, -60, -30, 0, -105, -105, 180, -195, -165, 165, 15],
  [120, -60, -30, 0, -105, -105, 180, -195, -165, 165, 15],
  [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  [120, -60, -30, 0, -105, -105, 180, -195, -165, 165, 15],
  [240, -120, -60, 0, -210, -210, 360, -390, -330, 330, 30],
  [-240, 120, 60, 0, 210, 210, -360, 390, 330, -330, -30],
  [-120, 60, 30, 0, 105, 105, -180, 195, 165, -165, -15],
  [570, -60, -30, 0, -330, -105, 180, -195, -390, -60, 15],
  [330, 60, 30, 0, -120, 105, -180, 195, -60, -390, -15],
  [-720, 810, 180, 0, 630, 405, -1080, 945, 990, -990, -315],
  [-1080, 990, 270, 0, 945, 720, -1620, 1530, 1485, -1485, -360],
  [1800, -900, 450, -450, -1575, -1575, 2250, -2925, -2475, 2475, 225]]

def base (pos : Bool) := if pos then positiveBase else negativeBase
def delta (pos : Bool) := if pos then positiveStep else negativeStep
def matrix (pos : Bool) (k : Int) := add (base pos) (delta pos) k

def B : Nat := 2^193
def H : Nat := 2^192
def ones := (B^11-1)/(B-1)
def mask := ones*(H-1)
def spanSize := 8*B^11
def pack (a b c d e : Nat) : Nat :=
  a + spanSize * (b + spanSize * (c + spanSize * (d + spanSize * e)))
def tab (f : Nat → Nat) := pack (f 0) (f 1) (f 2) (f 3) (f 4)
def lane (x i : Nat) := (x >>> (2126*i)) % spanSize
def dst (x i : Nat) := lane x i % 8
def vec (x i : Nat) := lane x i / 8
def mul (x y : Nat) := tab fun i =>
  let j := dst x i
  8 * ((vec x i + vec y j) &&& mask) + dst y j
def inv (x : Nat) := tab fun j =>
  let i := if dst x 0 = j then 0 else if dst x 1 = j then 1 else
           if dst x 2 = j then 2 else if dst x 3 = j then 3 else 4
  8 * ((H*ones - vec x i) &&& mask) + i
def one := pack 0 1 2 3 4
def pow (x : Nat) : Nat → Nat
  | 0 => one
  | n+1 => mul (pow x n) x

-- The omitted edges are a₁, a₃, y₁ and y₃ with one-based sheet numbers.
def a := pack 1 8 3 (8*B + 2) (8*B^2 + 4)
def y := pack 3 (8*B^3 + 1) 4 (8*B^4) (8*B^5 + 2)
def z := pack (8*B^6) (8*B^7 + 4) (8*B^8 + 3) (8*B^9 + 2) (8*B^10 + 1)

structure Strand where
  name : Nat
  arc : Nat
  path : Nat
deriving Inhabited

def top : List Strand :=
  [a, inv a, y, inv y, z, inv z].mapIdx fun i g => ⟨i,g,one⟩

def update (s : Strand) (g : Nat) : Strand :=
  ⟨s.name, mul (mul (inv g) s.arc) g, mul s.path g⟩

def step (state : List Strand × Int) (letter : Int) : List Strand × Int :=
  let (ss, w) := state
  let i := letter.natAbs - 1
  let u := ss.getD i default
  let v := ss.getD (i+1) default
  let ε : Int := if u.name % 2 = v.name % 2 then 1 else -1
  if letter > 0 then
    ((ss.set i v).set (i+1) (update u v.arc), w + ε)
  else
    ((ss.set i (update v (inv u.arc))).set (i+1) u, w - ε)

def twice : List Int := [-1,2,1,-3,4,3,-1,2,1,-3,4,3]
def braid (pos changed : Bool) : List Int :=
  [-4,-3,-3] ++ List.replicate 4 (if pos then 2 else -2) ++ [3,3,4] ++
  twice ++ [-1,2,1] ++ (if changed then List.replicate 59 3 else [-3]) ++ [4,3] ++ twice

def ends (x : Nat) := (List.range 5).map (dst x)
def rows (x : Nat) := (List.range 5).map (vec x)
def code (row : List Int) :=
  row.foldr (fun c v => (c % (H : Int)).toNat + B*v) 0
def walk (pos changed : Bool) :=
  let (ss,w) := (braid pos changed).foldl step (top,0)
  let atPort := fun i => ss.getD i default
  let cap := fun i => mul (atPort i).arc (atPort (i+1)).arc
  let pair := fun i => mul (atPort i).path (inv (atPort (i+1)).path)
  let raw := mul (mul (pair 2) (pair 4)) (pair 0)
  let lon := mul (pow (if w < 0 then a else inv a) w.natAbs) raw
  let rel := [cap 0, cap 2, cap 4, mul a (pow lon 15)]
  (ss.map Strand.name, w, ends lon, rel.map ends, rel.flatMap rows)
def expect (w : Int) (m : Matrix) :=
  ([4,1,0,3,2,5], w, [1,0,3,2,4], List.replicate 4 [0,1,2,3,4], m.map code)

theorem negative_zero : walk false false = expect 14 (matrix false 0) := by decide +kernel
theorem negative_one : walk false true = expect (-46) (matrix false 1) := by decide +kernel
theorem positive_zero : walk true false = expect 6 (matrix true 0) := by decide +kernel
theorem positive_one : walk true true = expect (-54) (matrix true 1) := by decide +kernel

#print axioms negative_zero
#print axioms negative_one
#print axioms positive_zero
#print axioms positive_one

-- The square rows are numbered from one, as in period.md.
def keep : List Nat := [1,2,3,4,5,6,9,10,16,18,20]
def square (pos : Bool) (k : Nat) : Matrix :=
  let m := matrix pos k
  keep.map fun i => m.getD (i-1) []

-- Fraction-free elimination. The front row is exchanged with the first
-- row having nonzero first entry. Each successful exchange flips sign.
def elim : Nat → Int → Matrix → Int
  | 0, _, _ => 0
  | _+1, _, [[x]] => x
  | n+1, den, m =>
    let idx := m.findIdx (fun r => r.headD 0 != 0)
    if idx == m.length then 0 else
    let row := m.getD idx []
    let piv := row.headD 0
    let rest := (m.set idx (m.headD [])).drop 1
    let next := rest.map (fun r =>
      let a := r.headD 0
      (r.drop 1).zipWith (fun x y => (piv*x - a*y)/den) (row.drop 1))
    let d := elim n piv next
    if idx == 0 then d else -d

def det (m : Matrix) := elim m.length 1 m
def formula (pos : Bool) (k : Int) : Int :=
  if pos then 609504-24876540*k else -534240+22013820*k
def determinants (pos : Bool) :=
  (List.range 12).all fun k => det (square pos k) == formula pos k

theorem minus_det : determinants false = true := by decide +kernel
theorem plus_det : determinants true = true := by decide +kernel
#print axioms minus_det
#print axioms plus_det
-- The final positive term in each sum is the one omitted row.
def sums : List (List Int) := [
  [-1,5,-6,7], [-1,-2,3,4,-6,8], [1,6,11], [1,2,-5,6,12],
  [1,2,-4,6,13], [4,9,14], [5,10,15], [-1,4,-6,9,-16,17],
  [-1,-2,4,5,-6,10,-18,19]]

def rowCheck (m : Matrix) : Bool :=
  m.length == 20 && m.all (fun r => r.length == 11) &&
  sums.all fun s => (List.range 11).all fun j =>
    (s.map fun i =>
      let c := (m.getD (i.natAbs-1) []).getD j 0
      if i < 0 then -c else c).sum == 0

def allRows (pos : Bool) : Bool :=
  rowCheck (base pos) && rowCheck (delta pos) &&
  ((base pos).getD 0 []).getD 10 0 == (-1) &&
  ((delta pos).getD 0 []).getD 10 0 == 15

theorem row_lattice : (allRows false && allRows true) = true := by decide +kernel

-- For each of the two pairs of kernel columns the final two positions
-- form the identity matrix. Test both constant and linear coefficients.
def ker2 : Matrix := [[1,1,0,0,1,1,0,1,0,1,0], [1,0,1,1,1,0,1,1,1,0,1]]
def ker3 : Matrix := [[0,0,0,0,0,0,0,0,2,1,0], [0,0,0,0,0,0,0,2,0,0,1]]
def kills (p : Int) (ks m : Matrix) : Bool :=
  ks.all fun v => m.all fun row => (row.zipWith (· * ·) v).sum % p == 0
def checkKernels (p : Int) (ks : Matrix) (pos : Bool) : Bool :=
  kills p ks (base pos) && kills p ks (delta pos)

theorem kernel_columns :
    (checkKernels 2 ker2 false && checkKernels 2 ker2 true &&
      checkKernels 3 ker3 false) = true := by decide +kernel

def minor (a : Matrix) (i j : Nat) : Int :=
  det ((a.eraseIdx (i-1)).map (fun row => row.eraseIdx (j-1)))

def residues (pos : Bool) (i j p : Nat) (v : Int) : Bool :=
  (List.range p).all fun k => minor (square pos k) i j % (p : Int) == v

theorem small_minors :
    (residues false 3 2 4 2 && residues true 3 2 4 2 &&
      residues false 2 8 9 3 && residues false 1 8 5 1 &&
      residues true 1 8 3 2) = true := by decide +kernel

theorem constants :
    Nat.gcd 534240 22013820 = 180 ∧ Nat.gcd 609504 24876540 = 12 ∧
      Nat.gcd 122299 2073045 = 1 := by decide +kernel

#print axioms row_lattice
#print axioms kernel_columns
#print axioms small_minors
#print axioms constants

-- In the negative family the crossing circle at the variable slot.
-- The straight interval is just before letter 26 of the prefixed word.
def circle : List Int := [-2,4,-1,0,2,2,-6,6,7,-6,1]
def enter :=
  let (ss,_) := ((braid false false).take 25).foldl step (top,0)
  mul (ss.getD 2 default).arc (ss.getD 3 default).arc

theorem circle_row :
    ends enter = [3,1,4,0,2] ∧ vec (mul enter enter) 0 = code circle := by
  decide +kernel

theorem detects :
    (List.range 4).all (fun k =>
      det ((square false k).set 2 circle) % 4 == 2) = true := by
  decide +kernel

#print axioms circle_row
#print axioms detects

end FiniteSlots
