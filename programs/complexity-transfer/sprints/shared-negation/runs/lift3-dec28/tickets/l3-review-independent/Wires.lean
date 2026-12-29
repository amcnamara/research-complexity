import Mathlib.Data.Nat.Basic

/-! A shared binary AND/OR computation and a one-complement selector level.
All indices describing the gates are fixed in advance. -/
namespace IndependentReview

inductive Gate where
  | bit : Bool → Gate
  | both : ℕ → ℕ → Gate
  | either : ℕ → ℕ → Gate

abbrev Values := ℕ → Bool

def Gate.dual : Gate → Gate
  | .bit b => .bit (!b)
  | .both i j => .either i j
  | .either i j => .both i j

-- A reference may name any earlier value. A new value becomes slot zero.
def Gate.push (v : Values) (op : Gate) : Values
  | 0 => match op with
    | .bit b => b
    | .both i j => v i && v j
    | .either i j => v i || v j
  | k+1 => v k

def flipBits (v : Values) : Values := fun i => !(v i)

private theorem dualPush (op : Gate) (v : Values) :
    Gate.push (flipBits v) op.dual = flipBits (Gate.push v op) := by
  funext i
  cases i with
  | zero =>
    cases op with
    | bit b => rfl
    | both i j | either i j =>
      simp only [Gate.push, Gate.dual, flipBits]
      cases v i <;> cases v j <;> rfl
  | succ => rfl

theorem dualDAG (ops : List Gate) (v : Values) :
    (ops.map Gate.dual).length = ops.length ∧
    (ops.map Gate.dual).foldl Gate.push v =
      flipBits (ops.foldl Gate.push (flipBits v)) := by
  refine ⟨List.length_map _, ?_⟩
  have aux (u : Values) : (ops.map Gate.dual).foldl Gate.push (flipBits u) =
      flipBits (ops.foldl Gate.push u) := by
    induction ops generalizing u with
    | nil => rfl
    | cons op tail ih => simp only [List.map_cons, List.foldl_cons, dualPush, ih]
  have eq : flipBits (flipBits v) = v := by funext i; simp [flipBits]
  simpa only [eq] using aux (flipBits v)

-- Parent i tests whether the window index is in its upper half.
def level (live cut : ℕ → Prop) (j : ℕ) : Prop :=
  live (j / 2) ∧ (j % 2 = 1 ↔ ∃ i, live i ∧ cut i)

private theorem oneStep (live cut : ℕ → Prop) (x : ℕ)
    (prev : ∀ i, live i ↔ i = x / 2) (bit : cut (x/2) ↔ x % 2 = 1) :
    ∀ j, level live cut j ↔ j = x := by
  have agg : (∃ i, live i ∧ cut i) ↔ x % 2 = 1 := by
    simp only [prev, exists_eq_left, bit]
  intro j
  rw [level, prev, agg]
  omega

def route (h p : ℕ) : ℕ → ℕ → Prop
  | 0 => fun i => i = 0
  | d+1 => level (route h p d) (fun i => (2*i+1)*2^(h-(d+1)) ≤ p)

theorem single (h p : ℕ) (bound : p < 2^h) (d : ℕ) (hd : d ≤ h) :
    ∀ i, route h p d i ↔ i = p / 2^(h-d) := by
  induction d with
  | zero =>
    intro i
    simp [route, Nat.div_eq_of_lt bound]
  | succ d ih =>
    rw [route]
    apply oneStep
    · have split : h - d = h - (d+1) + 1 := by omega
      intro i
      rw [ih (by omega), split, Nat.pow_succ, Nat.div_div_eq_div_mul]
    · have pos : 0 < 2^(h-(d+1)) := Nat.pow_pos (by decide)
      rw [← Nat.le_div_iff_mul_le pos]
      omega

theorem selected (D h p : ℕ) (range : p < D) (fits : D ≤ 2^h) (out : ℕ → Prop) :
    (∃ i < D, route h p h i ∧ out i) ↔ out p := by
  have ok : ∀ i, route h p h i ↔ i = p := by
    simpa using single h p (lt_of_lt_of_le range fits) h le_rfl
  constructor
  · rintro ⟨i, _, act, hi⟩
    rwa [(ok i).mp act] at hi
  · exact fun hp => ⟨p, range, (ok p).mpr rfl, hp⟩

#print axioms dualDAG
#print axioms single
#print axioms selected
end IndependentReview
