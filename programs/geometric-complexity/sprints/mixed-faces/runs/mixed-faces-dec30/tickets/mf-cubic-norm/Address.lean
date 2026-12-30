import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedAddress

variable {P D : Type*} [Fintype P] [DecidableEq P] [DecidableEq D]

/-- The sum in a single row of (3). P indexes patterns, D indexes digits.
The value of T at the copy's own digit is unused. -/
def contribution (c : D) (a : P → ℝ) (T : (P → D) → D → ℝ) (w : P → D) : ℝ :=
  ∑ u : P, if w u = c then 0 else a u * T (Function.update w u c) (w u)

/-- An address outside the q-slice receives only its q term. -/
theorem collapse (q : P) (c : D) (a : P → ℝ) (T : (P → D) → D → ℝ)
    (zero : ∀ z h, z q ≠ c → T z h = 0) (w : P → D) (away : w q ≠ c) :
    contribution c a T w = a q * T (Function.update w q c) (w q) := by
  unfold contribution
  rw [Finset.sum_eq_single q]
  · simp [away]
  · intro u _ hu
    have hz : (Function.update w u c) q ≠ c := by
      rw [Function.update_of_ne (Ne.symm hu)]
      exact away
    simp [zero _ _ hz]
  · simp

/-- The first row and any one mixed row in (3) after the block mass
has concentrated at q. The implications are exactly the zero-bound part. -/
structure Copy (q : P) (c : D) (a : P → ℝ) (y M : (P → D) → ℝ) where
  T : (P → D) → D → ℝ
  first : (P → D) → ℝ
  row : (P → D) → ℝ
  zeroT : ∀ z h, z q ≠ c → T z h = 0
  zeroFirst : ∀ w, w q ≠ c → first w = 0
  zeroRow : ∀ w, w q ≠ c → row w = 0
  firstEq : ∀ w, y w = first w + contribution c (fun _ => 1) T w
  rowEq : ∀ w, M w = row w + contribution c a T w

variable {q : P} {c c' : D} {a : P → ℝ} {y M : (P → D) → ℝ}

/-- The first row fixes the scalar off the slice, giving (4). -/
theorem firstForced (t : Copy q c a y M) (w : P → D) (away : w q ≠ c) :
    y w = t.T (Function.update w q c) (w q) := by
  rw [t.firstEq, t.zeroFirst _ away, collapse q c _ _ t.zeroT _ away,
      zero_add, one_mul]

/-- Every paid scalar has the value in (5) in any such copy. -/
theorem scalarForced (t : Copy q c a y M) (z : P → D) (h : D) (hh : h ≠ c) :
    t.T z h = if z q = c then y (Function.update z q h) else 0 := by
  by_cases hz : z q = c
  · rw [if_pos hz]
    have away : (Function.update z q h) q ≠ c := by simpa using hh
    rw [firstForced t _ away, Function.update_self, Function.update_idem]
    have back : Function.update z q c = z := by rw [← hz, Function.update_eq_self]
    rw [back]
  · rw [if_neg hz, t.zeroT z h hz]

theorem rowForced (t : Copy q c a y M) (w : P → D) (away : w q ≠ c) :
    M w = a q * y w := by
  rw [t.rowEq, t.zeroRow _ away, collapse q c _ _ t.zeroT _ away,
      zero_add, firstForced t _ away]

/-- Two copies, sharing the same first row and mixed row, suffice. -/
theorem productForced (t : Copy q c a y M) (u : Copy q c' a y M) (hne : c ≠ c') :
    ∀ w, M w = a q * y w := by
  intro w
  by_cases hw : w q = c
  · exact rowForced u w (hw ▸ hne : w q ≠ c')
  · exact rowForced t w hw

omit [DecidableEq P] in
/-- With nonnegative summands bounded by the mass, both slacks of a
residual bound are strictly positive on the slice. -/
theorem residualInterior (s x : ℝ) (hs : 0 < s) (hx : 0 ≤ x) (hxs : x ≤ s)
    (b : P → ℝ) (hb : ∀ u, 0 ≤ b u) (hbs : ∀ u, b u ≤ s)
    (hn : 0 < Fintype.card P) :
    let bound := ((Fintype.card P : ℝ) + 1) * s
    0 < bound + (x - ∑ u, b u) ∧ 0 < bound - (x - ∑ u, b u) := by
  dsimp
  have hlo : 0 ≤ ∑ u, b u := Finset.sum_nonneg (fun u _ => hb u)
  have hhi : ∑ u, b u ≤ (Fintype.card P : ℝ) * s := by
    simpa using Finset.sum_le_sum (s := Finset.univ) (fun u _ => hbs u)
  have hn' : 0 < (Fintype.card P : ℝ) := by exact_mod_cast hn
  constructor
  · linarith
  · linarith [mul_pos hn' hs]

/-- Explicit witness in (5). -/
def canonical (q : P) (c : D) (y : (P → D) → ℝ) (z : P → D) (h : D) : ℝ :=
  if z q = c then y (Function.update z q h) else 0

def residual (q : P) (c : D) (a : P → ℝ) (y : (P → D) → ℝ) (w : P → D) : ℝ :=
  a q * y w - contribution c a (canonical q c y) w

/-- The proposed residual (including for a = 1) meets each zero bound. -/
theorem residualZero (w : P → D) (away : w q ≠ c) :
    residual q c a y w = 0 := by
  unfold residual
  have hz : ∀ z h, z q ≠ c → canonical q c y z h = 0 :=
    fun z h ne => if_neg ne
  rw [collapse q c a _ hz _ away]
  simp [canonical]

/-- All preimages with two distinct copies have the canonical residual.
The value T z c is deliberately left unspecified. -/
theorem residualForced (t : Copy q c a y M) (u : Copy q c' a y M) (hne : c ≠ c')
    (w : P → D) : t.row w = residual q c a y w := by
  have same : contribution c a t.T w = contribution c a (canonical q c y) w := by
    unfold contribution
    refine Finset.sum_congr rfl ?_
    intro i _
    by_cases h : w i = c
    · simp [h]
    · rw [scalarForced t _ _ h]
      rfl
  unfold residual
  rw [← same, ← productForced t u hne w, t.rowEq]
  ring

/-- Both signs have exactly the required support when the mass is positive.
Here a is any row of the payload, including the constant first row. -/
theorem residualSlacks (q : P) (c : D) (s : ℝ) (hs : 0 < s)
    (ha : ∀ u, 0 ≤ a u ∧ a u ≤ 1) (hy : ∀ z, 0 ≤ y z ∧ y z ≤ s) (w : P → D) :
    let b := if w q = c then ((Fintype.card P : ℝ) + 1) * s else 0
    let x := residual q c a y w
    (w q = c → 0 < b + x ∧ 0 < b - x) ∧ (w q ≠ c → b + x = 0 ∧ b - x = 0) := by
  dsimp only
  constructor
  · intro hw
    rw [if_pos hw]
    have scale (i : P) (z : P → D) : 0 ≤ a i * y z ∧ a i * y z ≤ s :=
      ⟨mul_nonneg (ha i).1 (hy z).1,
        (mul_le_of_le_one_left (hy z).1 (ha i).2).trans (hy z).2⟩
    let term := fun i => if w i = c then 0 else
      a i * canonical q c y (Function.update w i c) (w i)
    have range (i : P) : 0 ≤ term i ∧ term i ≤ s := by
      unfold term
      split
      · exact ⟨le_rfl, hs.le⟩
      · unfold canonical
        split
        · exact scale _ _
        · rw [mul_zero]
          exact ⟨le_rfl, hs.le⟩
    haveI : Nonempty P := ⟨q⟩
    exact residualInterior s _ hs (scale q w).1 (scale q w).2 term
      (fun i => (range i).1) (fun i => (range i).2) Fintype.card_pos
  · intro hw
    simp [hw, residualZero w hw]

#print axioms residualZero
#print axioms residualForced
#print axioms residualSlacks
#print axioms collapse
#print axioms firstForced
#print axioms scalarForced
#print axioms rowForced
#print axioms productForced
#print axioms residualInterior

end MixedAddress
