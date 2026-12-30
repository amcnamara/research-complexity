import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace AdaptiveModes

/-- The cap in (21) passes the true excess strictly on the tested domain. -/
theorem payload (W R J T : ℝ) (h : 0 < W-R-2*J) (l : 0 ≤ T) (u : T ≤ J) :
    min (max 0 T) (max 0 (W-R-J)) = T ∧ T < W-R-J := by
  rw [max_eq_right l, max_eq_right (by linarith), min_eq_left (by linarith)]
  exact ⟨rfl, by linarith⟩

/-- Winner i is extreme in the chosen signed order among all close modes.
The increments h already include the scaling and the sign. -/
theorem extreme {ι : Type*} (f h : ι → ℝ) (i : ι) (δ : ℝ)
    (best : ∀ j, f j ≤ f i)
    (small : ∀ j, h j - h i < δ)
    (last : ∀ j, f i - δ < f j → h j ≤ h i) :
    ∀ j, f j + h j ≤ f i + h i := by
  intro j
  rcases lt_or_ge (f i - δ) (f j) with a | a
  · linarith [best j, last j a]
  · linarith [small j]

/-- Disjoint open supports of two tents in (24). -/
theorem separate (y a b H : ℝ) (sep : H ≤ b-a)
    (on : 0 < max 0 (H/2 - |y-a|)) : max 0 (H/2 - |y-b|) = 0 := by
  rcases lt_max_iff.mp on with u | u
  · exact (lt_irrefl _ u).elim
  apply max_eq_left
  linarith [le_abs_self (y-a), neg_le_abs (y-b)]

/-- A charge both certifies the exact read and gives a strict margin in (25). -/
theorem charged (t H K v : ℝ) (hk : 0 < K) (h : 0 < H)
    (c : 0 < max 0 (t - 3*H/8)) (u : v ≤ (K-1)*H) :
    min H (4*t) = H ∧ v < -K*H+24*K*max 0 (t-H/4) := by
  rcases lt_max_iff.mp c with a | a
  · exact (lt_irrefl _ a).elim
  rw [min_eq_left (by linarith), max_eq_right (by linarith)]
  refine ⟨rfl, ?_⟩
  linarith [mul_pos hk a, mul_pos hk h]

/-- Conditions of (26) stated directly with maximizing witnesses. The
comparison may have many ties. No uniqueness or finiteness assumption
is needed beyond attainment of the two maxima. -/
theorem verification {ι : Type*} (f d : ι → ℝ) (F G z : ℝ)
    (dpos : ∀ i, 0 ≤ d i)
    (bound : ∀ i, f i ≤ F) (attain : ∃ i, f i = F)
    (lower : G ≤ F) (covered : ∀ i, 0 < d i → f i ≤ G)
    (shifted : ∀ i, f i - d i ≤ z) (atShift : ∃ j, f j - d j = z) :
    max z G = F ∧ ((∀ i, f i = F → 0 < d i) → z < F) := by
  obtain ⟨i, hi⟩ := attain
  obtain ⟨j, hj⟩ := atShift
  have h : z ≤ F := by linarith [dpos j, bound j]
  constructor
  · apply le_antisymm (max_le h lower)
    rcases lt_or_ge 0 (d i) with c | c
    · exact le_max_of_le_right (by linarith [covered i c])
    · exact le_max_of_le_left (by linarith [shifted i])
  · intro all
    rcases (bound j).eq_or_lt with a | a
    · linarith [all j a]
    · linarith [dpos j]

/-- Combine a certified lower bound with a fallback. Priority goes to
the first on its strict domain, and to the second at equality outside. -/
theorem combine (a b p f : ℝ) (ha : a ≤ f) (hb : b ≤ f)
    (pass : 0 < p → a = f) :
    let d := max 0 p
    let y := b-d+max 0 (a-b+d)
    y = max a b ∧ (0 < p → 0 < a-b+d) ∧ (p ≤ 0 → b = f → a-b+d ≤ 0) := by
  dsimp only
  rcases lt_or_ge 0 p with h | h
  · rw [pass h, max_eq_right h.le, max_eq_right (by linarith), max_eq_left hb]
    constructor
    · linarith
    · constructor <;> intros <;> linarith
  · rw [max_eq_left h, sub_zero, add_zero]
    refine ⟨?_, by constructor <;> intros <;> linarith⟩
    rcases le_total a b with l | l
    · rw [max_eq_left (by linarith), max_eq_right l, add_zero]
    · rw [max_eq_right (by linarith), max_eq_left l]
      linarith

#print axioms combine
#print axioms payload
#print axioms extreme
#print axioms separate
#print axioms charged
#print axioms verification

end AdaptiveModes
