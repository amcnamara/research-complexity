import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace ApexOperands
open Finset

section Lists

variable {I J : Type*} [Fintype I] [Fintype J]

def loss (m : I → J → ℝ) (r : I → ℝ) (v : J → ℝ) : ℝ :=
  ∑ i, ∑ j, m i j * (r i - v j)

/-- The whole cost of a supported selection is read from its two margins. -/
theorem margins (m : I → J → ℝ) (r : I → ℝ) (v : J → ℝ) :
    loss m r v = (∑ i, (∑ j, m i j) * r i) - ∑ j, (∑ i, m i j) * v j := by
  unfold loss
  simp only [mul_sub, sum_sub_distrib, sum_mul]
  rw [sum_comm (s := univ) (t := univ) (f := fun j i => m i j * v j)]

theorem sameLoss (m n : I → J → ℝ) (r : I → ℝ) (v : J → ℝ)
    (rows : ∀ i, ∑ j, m i j = ∑ j, n i j)
    (cols : ∀ j, ∑ i, m i j = ∑ i, n i j) :
    loss m r v = loss n r v := by
  rw [margins, margins]
  simp only [rows, cols]

/-- The two degree lists force every chosen incidence, including every
    extra equality, to attain at any other price with the same lists.
    Nothing is required about pairs outside the respective supports. -/
theorem transfer (m n : I → J → ℝ) (r : I → ℝ) (v : J → ℝ)
    (rows : ∀ i, ∑ j, m i j = ∑ j, n i j)
    (cols : ∀ j, ∑ i, m i j = ∑ i, n i j)
    (pos : ∀ i j, 0 ≤ m i j)
    (legal : ∀ i j, m i j ≠ 0 → v j ≤ r i)
    (attain : ∀ i j, n i j ≠ 0 → r i = v j) :
    ∀ i j, m i j ≠ 0 → r i = v j := by
  have zero : loss m r v = 0 := by
    rw [sameLoss m n r v rows cols]
    apply sum_eq_zero
    intro i _
    apply sum_eq_zero
    intro j _
    by_cases h : n i j = 0
    · rw [h, zero_mul]
    · rw [attain i j h, sub_self, mul_zero]
  have nn (i : I) (j : J) : 0 ≤ m i j * (r i - v j) := by
    by_cases h : m i j = 0
    · rw [h, zero_mul]
    · exact mul_nonneg (pos i j) (sub_nonneg.mpr (legal i j h))
  intro i j h
  have hi : ∑ j, m i j * (r i - v j) = 0 :=
    (sum_eq_zero_iff_of_nonneg (fun i _ => sum_nonneg (fun j _ => nn i j))).mp
      zero i (mem_univ i)
  have hij : m i j * (r i - v j) = 0 :=
    (sum_eq_zero_iff_of_nonneg (fun j _ => nn i j)).mp hi j (mem_univ j)
  exact sub_eq_zero.mp ((mul_eq_zero.mp hij).resolve_left h)

/-- A coded list is enough when attaining on its support transports
    every equality in the original record.  Both directions are needed. -/
theorem identify (m n : I → J → ℝ) (r s : I → ℝ) (u v : J → ℝ)
    (rows : ∀ i, ∑ j, m i j = ∑ j, n i j)
    (cols : ∀ j, ∑ i, m i j = ∑ i, n i j)
    (posM : ∀ i j, 0 ≤ m i j) (posN : ∀ i j, 0 ≤ n i j)
    (legalM : ∀ i j, m i j ≠ 0 → v j ≤ s i)
    (legalN : ∀ i j, n i j ≠ 0 → u j ≤ r i)
    (attM : ∀ i j, m i j ≠ 0 → r i = u j)
    (attN : ∀ i j, n i j ≠ 0 → s i = v j)
    (E F : I → J → Prop)
    (spanM : (∀ i j, m i j ≠ 0 → s i = v j) → ∀ i j, E i j → F i j)
    (spanN : (∀ i j, n i j ≠ 0 → r i = u j) → ∀ i j, F i j → E i j) :
    E = F := by
  have h := spanM (transfer m n s v rows cols posM legalM attN)
  have k := spanN (transfer n m r u (fun i => (rows i).symm)
    (fun j => (cols j).symm) posN legalN attM)
  funext i j
  exact propext ⟨h i j, k i j⟩

end Lists

/-- At most dim V extra incidences suffice, using independent price forms. -/
theorem sparseWitness {V : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] (s : Set (V →ₗ[ℝ] ℝ)) :
    ∃ b : Finset (V →ₗ[ℝ] ℝ), (↑b : Set _) ⊆ s ∧
      b.card ≤ Module.finrank ℝ (V →ₗ[ℝ] ℝ) ∧
      ∀ w : V, (∀ f ∈ b, f w = 0) → ∀ f ∈ s, f w = 0 := by
  classical
  obtain ⟨t, ht, hs, hi⟩ := exists_linearIndependent ℝ s
  letI : Finite t := hi.finite
  letI : Fintype t := Fintype.ofFinite t
  refine ⟨t.toFinset, by simpa using ht, ?_, ?_⟩
  · simpa using hi.fintype_card_le_finrank
  · intro w hw f hf
    have sub : Submodule.span ℝ t ≤
        LinearMap.ker (LinearMap.applyₗ (R := ℝ) (M₂ := ℝ) w) := by
      apply Submodule.span_le.mpr
      intro g hg
      exact hw g (by simpa using hg)
    exact sub (hs.ge (Submodule.subset_span hf))

/-- If the chosen rows are still equal, any further equality in their
    span is still equal after resolving the named addition values. -/
theorem readGap (r x u v : ℝ) (selected : r = x) (row : x-u = 0)
    (read : u = v) : r = v := by linarith

/-- One ordered pair of names cannot realize two nonparallel readings. -/
theorem ray (a b x y u v : ℝ) (ha : a ≠ 0)
    (one : a*x = b*u) (two : a*y = b*v) : x*v-y*u = 0 := by
  apply (mul_eq_zero.mp (show a * (x*v-y*u) = 0 by
    linear_combination v * one - u * two)).resolve_left ha

/-- The data count in each group outside its enabled mode. -/
theorem disabled (s a u : ℝ) (hu : 0 ≤ u)
    (zero : (s-a-u)^2 + u = 0) : s = a ∧ u = 0 := by
  have : u = 0 := by nlinarith [sq_nonneg (s-a-u)]
  constructor
  · rw [this] at zero
    nlinarith
  · exact this

theorem enabled (s u : ℝ) (zero : (s-u)^2 = 0) : s = u := by nlinarith

/-- Selector correction when the one selector bit lies in the block. -/
theorem cancel (s a : ℝ) (bit : s*s = s) : a*(s-s^2) = 0 := by
  rw [pow_two, bit, sub_self, mul_zero]

/-- A topological reading uses only earlier named wires. At a price
    attaining each primary choice the very same reading is exact. -/
theorem resolve {V : Type*} (active : V → Prop) (a b : ℕ → V → ℝ)
    (step : ∀ i w, active w → (∀ j, j < i → a j w = b j w) → a i w = b i w) :
    ∀ i w, active w → a i w = b i w := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro w hw
    exact step i w hw (fun j hj => ih j hj w hw)

/-- For any primary selection, mark at most dim V further actual
    incidences. If all marks still attain, every old tie still attains. -/
theorem markTies {I J V : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] (old : I → J → Prop)
    (r : V → I → ℝ) (v : V → J → ℝ) (chosen : I → J)
    (f : J → V →ₗ[ℝ] ℝ)
    (correct : ∀ w, (∀ i, r w i = v w (chosen i)) → ∀ j, f j w = v w j) :
    ∃ s : Finset (I × J), (∀ e ∈ s, old e.1 e.2) ∧
      s.card ≤ Module.finrank ℝ (V →ₗ[ℝ] ℝ) ∧
      ∀ w, (∀ i, r w i = v w (chosen i)) →
        (∀ e ∈ s, r w e.1 = v w e.2) → ∀ i j, old i j → r w i = v w j := by
  classical
  let gap (e : I × J) := f (chosen e.1) - f e.2
  let S := gap '' {e | old e.1 e.2}
  obtain ⟨b, sub, card, spans⟩ := sparseWitness S
  have pick : ∀ l : ↥b, ∃ e, old e.1 e.2 ∧ gap e = l.val := by
    intro l
    exact sub l.property
  choose rep att eq using pick
  refine ⟨b.attach.image rep, ?_, ?_, ?_⟩
  · intro e he
    obtain ⟨l, _, rfl⟩ := mem_image.mp he
    exact att l
  · exact card_image_le.trans (by simpa using card)
  · intro w primary extra i j hij
    have ok := correct w primary
    have zero : ∀ l ∈ b, l w = 0 := by
      intro l hl
      let x : ↥b := ⟨l, hl⟩
      have h := extra (rep x) (mem_image.mpr ⟨x, mem_attach _ _, rfl⟩)
      rw [show l = gap (rep x) from (eq x).symm]
      simp only [gap, LinearMap.sub_apply, ok, ← primary, h, sub_self]
    have step := spans w zero (gap (i,j)) ⟨(i,j), hij, rfl⟩
    simpa only [gap, LinearMap.sub_apply, ok, ← primary, sub_eq_zero] using step

/-- Decoding the unordered indices from a sum and a sum of squares. -/
theorem pairIndex (i j x y : ℤ) (s : i+j = x+y) (q : i^2+j^2 = x^2+y^2) :
    (i = x ∧ j = y) ∨ (i = y ∧ j = x) := by
  have h2 : 2*((i-x)*(i-y)) = 0 := by
    linear_combination q + (i-j-x-y)*s
  have h : (i-x)*(i-y) = 0 := by linarith
  rcases mul_eq_zero.mp h with h | h
  · left; constructor <;> linarith
  · right; constructor <;> linarith

#print axioms resolve
#print axioms markTies
#print axioms pairIndex
#print axioms margins
#print axioms sameLoss
#print axioms transfer
#print axioms identify
#print axioms sparseWitness
#print axioms readGap
#print axioms ray
#print axioms disabled
#print axioms enabled
#print axioms cancel

end ApexOperands
