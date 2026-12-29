import Std

/-!
Arithmetic certificate for the literal six-plat. No external Lean packages.
The five lanes of a word, low lane first, have twelve octal digits each.
The last digit is the endpoint sheet (zero based). The preceding eleven are
the generator edge coefficients mod four in table order after the tree gauge.
No carries between coefficients occur in the operations below.
-/
namespace RingPeriod

def pack (a b c d e : Nat) : Nat :=
  a + 8^12 * (b + 8^12 * (c + 8^12 * (d + 8^12 * e)))

def tab (f : Nat → Nat) : Nat := pack (f 0) (f 1) (f 2) (f 3) (f 4)
def lane (x i : Nat) := (x >>> (36*i)) % (8^12)
def dst (x i : Nat) := lane x i % 8
def vec (x i : Nat) := lane x i / 8
def mask := 0o33333333333

def mul (x y : Nat) : Nat := tab fun i =>
  let j := dst x i
  8 * ((vec x i + vec y j) &&& mask) + dst y j

def inv (x : Nat) : Nat := tab fun j =>
  let i := if dst x 0 = j then 0 else if dst x 1 = j then 1 else
           if dst x 2 = j then 2 else if dst x 3 = j then 3 else 4
  8 * ((0o44444444444 - vec x i) &&& mask) + i

def one := pack 0 1 2 3 4

def pow (x : Nat) : Nat → Nat
  | 0 => one
  | n+1 => mul (pow x n) x

-- Edges a1, a3, y1 and y3 form the tree (sheets here numbered from one).
def a := pack 1 (8^11) 3 (8^10 + 2) (8^9 + 4)
def y := pack 3 (8^8 + 1) 4 (8^7) (8^6 + 2)
def z := pack (8^5) (8^4 + 4) (8^3 + 3) (8^2 + 2) (8 + 1)

structure Strand where
  name : Nat
  arc : Nat
  path : Nat
deriving Inhabited

def top : List Strand :=
  [a, inv a, y, inv y, z, inv z].mapIdx fun i g => ⟨i, g, one⟩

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

def block : List Int := [-1, 2, 1, -3, 4, 3]
def twice := block ++ block
def braid (changed : Bool) :=
  twice ++ [-1, 2, 1] ++ (if changed then List.replicate 59 3 else [-3]) ++ [4, 3] ++ twice

def ends (x : Nat) := (List.range 5).map (dst x)
def rows (x : Nat) := (List.range 5).map (vec x)

def computeWalk (changed : Bool) :=
  let (ss, w) := (braid changed).foldl step (top, 0)
  let port := fun i => ss.getD i default
  let cap := fun i => mul (port i).arc (port (i+1)).arc
  -- The permutation check below verifies the down and up positions in order.
  let pair := fun i => mul (port i).path (inv (port (i+1)).path)
  let raw := mul (mul (pair 2) (pair 4)) (pair 0)
  let lon := mul (pow (if w < 0 then a else inv a) w.natAbs) raw
  let rel := [cap 0, cap 2, cap 4, mul a (pow lon 15)]
  (ss.map Strand.name, w, ends lon, rel.map ends, rel.flatMap rows)

def oldRows : List Nat := [
  0o33001010013, 0o01003030101, 0o13300300311, 0o30100101130, 0o00300010000,
  0o11033000031, 0o00130000000, 0o02033003100, 0o03010000013, 0o03011301300,
  0o00010030000, 0o03311010303, 0o33111101033, 0o11330303301, 0o01133133100,
  0o02000030102, 0o13320303003, 0o30200301230, 0o02222333301, 0o30002303030]

def newRows : List Nat := [
  0o11202111322, 0o23202333232, 0o31103203002, 0o12301202003, 0o00300010000,
  0o33232303122, 0o00130000000, 0o20232302231, 0o21211101322, 0o21212002213,
  0o00010030000, 0o21112111212, 0o33113303211, 0o11332101123, 0o23332032231,
  0o00200131301, 0o11122202020, 0o32202002011, 0o22021131031, 0o12221222121]

def expected (w : Int) (rs : List Nat) :=
  ([4,1,0,3,2,5], w, [1,0,3,2,4], List.replicate 4 [0,1,2,3,4], rs)

set_option maxHeartbeats 4000000 in
theorem first_walk : computeWalk false = expected 10 oldRows := by decide +kernel

set_option maxHeartbeats 4000000 in
theorem second_walk : computeWalk true = expected (-50) newRows := by decide +kernel

#print axioms first_walk
#print axioms second_walk

-- Octal digits of a vector correspond to the 11 retained edges.
def bitcode (x : Nat) : Nat :=
  ((x >>> 0) % 2) * 8^0 +
  ((x >>> 1) % 2) * 8^1 +
  ((x >>> 2) % 2) * 8^2 +
  ((x >>> 3) % 2) * 8^3 +
  ((x >>> 4) % 2) * 8^4 +
  ((x >>> 5) % 2) * 8^5 +
  ((x >>> 6) % 2) * 8^6 +
  ((x >>> 7) % 2) * 8^7 +
  ((x >>> 8) % 2) * 8^8 +
  ((x >>> 9) % 2) * 8^9 +
  ((x >>> 10) % 2) * 8^10
def dot (r x : Nat) : Nat :=
  ((r >>> 0) % 8) * ((x >>> 0) % 8) +
  ((r >>> 3) % 8) * ((x >>> 3) % 8) +
  ((r >>> 6) % 8) * ((x >>> 6) % 8) +
  ((r >>> 9) % 8) * ((x >>> 9) % 8) +
  ((r >>> 12) % 8) * ((x >>> 12) % 8) +
  ((r >>> 15) % 8) * ((x >>> 15) % 8) +
  ((r >>> 18) % 8) * ((x >>> 18) % 8) +
  ((r >>> 21) % 8) * ((x >>> 21) % 8) +
  ((r >>> 24) % 8) * ((x >>> 24) % 8) +
  ((r >>> 27) % 8) * ((x >>> 27) % 8) +
  ((r >>> 30) % 8) * ((x >>> 30) % 8)
def accepts (rs : List Nat) (m x : Nat) : Bool :=
  rs.all fun r => dot r x % m == 0


-- Natural-number codes of binary assignments and their possible lifts.
abbrev Binary := Fin 2048
def ok (rs : List Nat) (x : Binary) := accepts rs 2 (bitcode x.val) = true
def lift (rs : List Nat) (x t : Binary) :=
  accepts rs 4 (bitcode x.val + 2 * bitcode t.val) = true
def u : Binary := 951
def v : Binary := 1501
def w : Binary := 1642

set_option maxHeartbeats 8000000
set_option maxRecDepth 12500

theorem vectors : [u, v, w].map (fun x => bitcode x.val) =
    [0o01110110111, 0o10111011101, 0o11001101010] := by decide +kernel

theorem binary_kernels : ∀ x : Binary,
    (ok oldRows x ↔ x = 0 ∨ x = u ∨ x = v ∨ x = w) ∧
    (ok newRows x ↔ x = 0 ∨ x = u ∨ x = v ∨ x = w) := by
  unfold ok
  decide +kernel

theorem old_lifts (x : Binary) (h : ok oldRows x) : ∃ t : Binary, lift oldRows x t := by
  have hx := (binary_kernels x).1.mp h
  unfold lift
  rcases hx with rfl | rfl | rfl | rfl
  · exact ⟨0, by decide +kernel⟩
  · exact ⟨413, by decide +kernel⟩
  · exact ⟨401, by decide +kernel⟩
  · exact ⟨409, by decide +kernel⟩

theorem new_lift : lift newRows w 409 := by
  unfold lift
  decide +kernel

theorem blocked : ∀ t : Binary, ¬ lift newRows u t := by
  unfold lift
  decide +kernel

theorem lift_change :
    (∀ x : Binary, ok oldRows x → ∃ t : Binary, lift oldRows x t) ∧
    (∃ x : Binary, ok newRows x ∧ ∀ t : Binary, ¬ lift newRows x t) := by
  refine ⟨old_lifts, u, ?_, blocked⟩
  exact (binary_kernels u).2.mpr (Or.inr (Or.inl rfl))

#print axioms vectors
#print axioms binary_kernels
#print axioms old_lifts
#print axioms new_lift
#print axioms blocked
#print axioms lift_change

end RingPeriod
