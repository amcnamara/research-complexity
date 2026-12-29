import Std

/- Independent local checks for a shared AND/OR pool. -/
namespace SharedParity

abbrev Point := Bool × Bool

inductive Wire where
  | left | right | first | second

-- Normalize the terminal gates to corner indicators. Every test can
-- complement its wire, pin it, or be a constant.
def readWire (p q : Point) (x : Point) : Wire → Bool
  | .left => x.1
  | .right => x.2
  | .first => decide (x = p)
  | .second => decide (x = q)

abbrev Term := List (Wire × (Bool → Bool))

def atom (p q : Point) : Term → Point → Bool
  | [], _ => true
  | (w, f) :: t, x => f (readWire p q x w) && atom p q t x

def opposite (x : Point) : Point := (!x.1, !x.2)

private theorem axis (x y : Bool) : y = x ∨ y = !x := by
  cases x <;> cases y <;> decide

private theorem corner (x y p : Point) (hy : y ≠ p) :
    decide (y = p) = decide (x = p) ∨
    decide (y = p) = decide (opposite x = p) := by
  by_cases h : x = p
  · have hn : opposite x ≠ p := by
      rw [← h]
      exact fun e => (Bool.not_eq_self x.1).mp (congrArg Prod.fst e)
    exact .inr (by simp [hy, hn])
  · exact .inl (by simp [hy, h])

-- Every point outside the two corners passes every test that accepts
-- an opposite pair. The two gate corners need not differ.
theorem fill (p q x y : Point) (t : Term) (hx : atom p q t x = true)
    (ho : atom p q t (opposite x) = true) (hp : y ≠ p) (hq : y ≠ q) :
    atom p q t y = true := by
  induction t with
  | nil => rfl
  | cons head tail ih =>
    obtain ⟨w, f⟩ := head
    simp only [atom, Bool.and_eq_true] at hx ho ⊢
    refine ⟨?_, ih hx.2 ho.2⟩
    have h : readWire p q y w = readWire p q x w ∨
        readWire p q y w = readWire p q (opposite x) w := by
      cases w with
      | left => exact axis x.1 y.1
      | right => exact axis x.2 y.2
      | first => exact corner x y p hp
      | second => exact corner x y q hq
    rcases h with e | e
    · rw [e]; exact hx.1
    · rw [e]; exact ho.1

private theorem cover (p q x y : Point) (t : Term) (hx : atom p q t x = true)
    (ho : atom p q t (opposite x) = true) : atom p q t y = true ∨ y = p ∨ y = q := by
  by_cases hp : y = p
  · exact .inr (.inl hp)
  by_cases hq : y = q
  · exact .inr (.inr hq)
  exact .inl (fill p q x y t hx ho hp hq)

abbrev A : Point := (false, false)
abbrev B : Point := (false, true)
abbrev C : Point := (true, false)
abbrev D : Point := (true, true)

-- Twice the absolute weight on the diagonal opposite the two arguments.
def wt (p q u v : Point) : Int :=
  if (u = p ∨ u = q) ∧ (v = p ∨ v = q) then 1 else 2

def bit (a : Bool) : Int := if a then 1 else 0

def score (p q : Point) (a b c d : Bool) : Int :=
  wt p q B C * (bit a + bit d) - wt p q A D * (bit b + bit c)

set_option synthInstance.maxSize 1024 in
set_option maxHeartbeats 2000000 in
private theorem arithmetic (p q : Point) : ∀ a b c d : Bool,
    (a = true → d = true → (b = true ∨ B = p ∨ B = q) ∧ (c = true ∨ C = p ∨ C = q)) →
    (b = true → c = true → (a = true ∨ A = p ∨ A = q) ∧ (d = true ∨ D = p ∨ D = q)) →
    (score p q a b c d).natAbs ≤ 2 := by
  obtain ⟨i,j⟩ := p
  obtain ⟨k,l⟩ := q
  cases i <;> cases j <;> cases k <;> cases l <;> decide

theorem uniform (p q : Point) (t : Term) :
    (score p q (atom p q t A) (atom p q t B) (atom p q t C) (atom p q t D)).natAbs ≤ 2 := by
  apply arithmetic
  · exact fun a d => ⟨cover p q A B t a d, cover p q A C t a d⟩
  · exact fun b c => ⟨cover p q B A t b c, cover p q B D t b c⟩

theorem totals (p q : Point) :
    6 ≤ 2 * (wt p q B C + wt p q A D) ∧ (score p q true true true true).natAbs ≤ 2 := by
  refine ⟨?_, uniform p q []⟩
  obtain ⟨i,j⟩ := p
  obtain ⟨k,l⟩ := q
  cases i <;> cases j <;> cases k <;> cases l <;> decide

-- Hold all other inputs and one proposed output per selected gate
-- fixed. Each sibling is now known, even when supplied by an earlier
-- selected gate. zero/one are the direct tests on the raw private bit.
structure Row where
  zero : Bool
  one : Bool
  neg : Bool
  sibling : Bool
  out : Bool

def fits (r : Row) (x : Bool) : Bool :=
  (if x then r.one else r.zero) && decide (((x ^^ r.neg) && r.sibling) = r.out)

def factor (r : Row) : Int :=
  let keep0 := if r.neg then r.one else r.zero
  let keep1 := if r.neg then r.zero else r.one
  (if r.neg then -1 else 1) *
    (if keep0 then
       if keep1 then bit r.sibling * (if r.out then -1 else 1)
       else bit (!r.out)
     else if keep1 then -bit (decide (r.out = r.sibling))
     else 0)

theorem kernel (r : Row) : bit (fits r false) - bit (fits r true) = factor r := by
  obtain ⟨a,b,c,d,e⟩ := r
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

-- F may observe all the proposed outputs, their other uses, and the
-- unselected wires. It has no remaining direct use of any private bit.
def expand (F : Int) : List Row → Int
  | [] => F
  | r :: rs => (if fits r false then expand F rs else 0) -
               (if fits r true then expand F rs else 0)

private theorem act (b : Bool) (t : Int) : (if b then t else 0) = bit b * t := by
  cases b <;> simp [bit]

theorem contract (rs : List Row) (F : Int) :
    expand F rs = rs.foldr (fun r t => factor r * t) F := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    rw [expand, act, act, ← Int.sub_mul, kernel, ih, List.foldr_cons]

-- Exact numerator P(r) = 2^r beta(r). This avoids fractions in all
-- residue and slack comparisons.
def price (r : Nat) := (r % 3 + 1) * 4^(r / 3)

theorem three (r : Nat) : price (r + 3) = 4 * price r := by
  unfold price
  rw [Nat.add_mod_right, Nat.add_div_right r (by decide), Nat.pow_succ]
  ac_rfl

theorem growth : ∀ r : Nat,
    price (r+1) ≤ 2 * price r ∧ price (r+2) ≤ 3 * price r
  | 0 | 1 | 2 => by decide
  | n+3 => by
    rw [three (n+1), three (n+2), three n]
    have h := growth n
    omega

private theorem blocks (d b : Nat) (step : ∀ r, price (r+d) ≤ b * price r) (n k : Nat) :
    price (n+d*k) ≤ b^k * price n := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.mul_succ, ← Nat.add_assoc, Nat.pow_succ]
    exact Nat.le_trans (step _) (Nat.le_trans (Nat.mul_le_mul_left b ih) (by
      apply Nat.le_of_eq
      ac_rfl))

private theorem spareGates (n k : Nat) : price (n+k) ≤ 2^k * price n := by
  simpa using blocks 1 2 (fun r => (growth r).1) n k

theorem residual : ∀ s : Nat, price s * 2^(s/3) ≤ 2^s
  | 0 | 1 | 2 => by decide
  | s+3 => by
    rw [three, Nat.add_div_right s (by decide), Nat.pow_succ, Nat.pow_add 2 s 3]
    calc
      _ = (price s * 2^(s/3)) * (4 * 2) := by ac_rfl
      _ ≤ _ := Nat.mul_le_mul_right 8 (residual s)

-- With a spare input, divide both sides of the desired mass comparison
-- by 2^(n-1) and clear denominators to get this inequality.
theorem spare (a c s r : Nat) (h : 2*a + 3*c + s ≤ r) :
    price r * 2^(c + s/3) ≤ 3^a * 2^(r - 2*a) := by
  obtain ⟨k, rfl⟩ := Nat.le.dest h
  have h₁ := blocks 3 4 (fun r => Nat.le_of_eq (three r)) s c
  have h₂ := blocks 2 3 (fun r => (growth r).2) (s+3*c) a
  have h₃ := spareGates (s+3*c+2*a) k
  have bound := Nat.le_trans h₃ (Nat.mul_le_mul_left _ (Nat.le_trans h₂ (Nat.mul_le_mul_left _ h₁)))
  rw [show 2*a + 3*c + s + k - 2*a = k + 3*c + s by omega,
      show 2*a + 3*c + s + k = s + 3*c + 2*a + k by omega]
  calc
    _ ≤ _ := Nat.mul_le_mul_right _ bound
    _ = 3^a * (2^k * 2^(3*c) * (price s * 2^(s/3))) := by
      rw [Nat.pow_add 2 c, Nat.pow_mul 2 3, show 2^3 = 4 * 2 by decide, Nat.mul_pow]
      ac_rfl
    _ ≤ 3^a * (2^k * 2^(3*c) * 2^s) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ (residual s))
    _ = _ := by rw [Nat.pow_add 2 (k+3*c), Nat.pow_add 2 k]

-- With only pairs use P(4)=8, leaving room for the signed imbalance.
theorem noSpare (a r : Nat) (ha : 2 ≤ a) (hr : 2*a ≤ r) :
    price r ≤ (3^a - 1) * 2^(r - 2*a) := by
  obtain ⟨k, rfl⟩ := Nat.le.dest hr
  rw [Nat.add_sub_cancel_left, Nat.mul_comm _ (2^k)]
  refine Nat.le_trans (spareGates _ _) (Nat.mul_le_mul_left _ ?_)
  obtain ⟨t, rfl⟩ := Nat.le.dest ha
  rw [Nat.mul_add, Nat.pow_add 3 2]
  refine Nat.le_trans (blocks 2 3 (fun r => (growth r).2) 4 t) ?_
  have h : 0 < 3^t := Nat.pow_pos (by decide)
  rw [show price 4 = 8 by decide]
  omega

#print axioms fill
#print axioms uniform
#print axioms totals
#print axioms kernel
#print axioms contract
#print axioms growth
#print axioms residual
#print axioms spare
#print axioms noSpare

end SharedParity
