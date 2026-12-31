import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Coordinates are unnormalized until the last division by m+1.
   In the gap estimates we divide by the positive v reading. -/
namespace LocalApex.Threshold
open Finset
variable {I G : Type}

/-- Every cell with the center retains a row. -/
theorem spareOne (rows : Finset I) (S : Finset G) (bad : G → I)
    (room : S.card < rows.card) :
    ∃ j ∈ rows, ∀ g ∈ S, j ≠ bad g := by
  classical
  by_contra none
  have sub : rows ⊆ S.image bad := by
    intro j hj
    by_contra h
    exact none ⟨j,hj,fun g hg same => h (mem_image.mpr ⟨g,hg,same.symm⟩)⟩
  exact (not_lt_of_ge ((card_le_card sub).trans card_image_le)) room

theorem paid (s : Finset I) (f : I → ℝ) (center : ℝ)
    (hne : s.Nonempty) (hn : ∀ j ∈ s, 0 ≤ f j)
    (pair : ∀ j ∈ s, 0 ≤ center + f j) :
    0 ≤ center + ∑ j ∈ s, f j := by
  obtain ⟨j,hj⟩ := hne
  exact (pair j hj).trans (add_le_add_left (single_le_sum hn hj) _)

theorem extrapolate (x m p B shift : ℝ) :
    2 * (x + m*p*B + shift) - (x + (2*m*p+m)*B + shift) =
    x - m*B + shift := by ring

theorem emptyPrice (x lift : ℝ) (rows : Finset I) (offset : I → ℝ)
    (mean : (∑ j ∈ rows, offset j) = 0) :
    x - rows.card * lift + (∑ j ∈ rows, (x + lift + offset j)) =
    (rows.card + 1 : ℝ)*x := by
  rw [sum_add_distrib, sum_const, mean, nsmul_eq_mul]
  ring

/-- Either the positive copy pays at the center or the residual
    copy pays at the ordinary row. This covers both with one estimate. -/
theorem pairSlack {m B x y sc sj : ℝ} (hm : 4 ≤ m) (hb : 0 < B)
    (hc : -(B/2) ≤ x) (hj : -(B/2) ≤ y)
    (sum : 2*m*B ≤ sc+sj) :
    0 ≤ (x - m*B + sc) + (y + B + sj) := by
  linarith [mul_le_mul_of_nonneg_right hm hb.le]

/-- The same pair violates every tested gap with nonpositive target reading. -/
theorem pairOutside {m B x y : ℝ} (hm : 4 ≤ m) (hb : 0 < B)
    (hc : x ≤ 0) (hj : y ≤ B/2) :
    (x - m*B) + (y + B) < 0 := by
  linarith [mul_le_mul_of_nonneg_right hm hb.le]

/-- A zero slack in a cell is inherited by every member of a refinement. -/
theorem inheritZero (s : Finset I) (f : I → ℝ) (hn : ∀ j ∈ s, 0 ≤ f j)
    (zero : (∑ j ∈ s, f j) = 0) (i : I) (hi : i ∈ s) : f i = 0 := by
  exact le_antisymm ((single_le_sum hn hi).trans_eq zero) (hn i hi)

/-- Undoing a common offset leaves both physical inequalities and either
    prescribed equality unchanged. -/
theorem removeOffset (l r z a b : ℝ) :
    (z - (a+b)) - (l-a) = z - (l+b) ∧
    (z - (a+b)) - (r-b) = z - (r+a) := by
  constructor <;> ring

/-- Either the residual shift or one positive shift is zero, once
    one input equality per flag is forced. -/
theorem zeroShift (s : Finset I) (l r z : I → ℝ)
    (choice : ∀ i ∈ s, z i = l i ∨ z i = r i) :
    (∑ i ∈ s, (z i - l i)) = 0 ∨ ∃ i ∈ s, z i - r i = 0 := by
  by_cases h : ∃ i ∈ s, z i - r i = 0
  · exact Or.inr h
  left
  refine sum_eq_zero fun i hi => ?_
  rcases choice i hi with e | e
  · exact sub_eq_zero.mpr e
  exact (h ⟨i,hi,sub_eq_zero.mpr e⟩).elim

/-- A first slot equality and the second slot inequality force the gap
    when the only remaining shift is zero. -/
theorem direct {a y z off : ℝ}
    (first : z = a + off) (other : y + off ≤ z) : 0 ≤ a - y := by
  linarith

/-- Any pair of records agrees only on bits also matched by the center.
    Here each column differs from the center on at most one record. -/
theorem common {B : Type} (bit : I → B) (c : B)
    (rare : ∀ i j, bit i ≠ c → bit j ≠ c → i = j)
    {i j : I} (diff : i ≠ j) (agree : bit i = bit j) : bit i = c := by
  by_contra hi
  exact diff (rare i j hi (by rwa [← agree]))

theorem groupCount (rows : Finset I) (groups : Finset G) (assign : I → G)
    (useGroup : ∀ i ∈ rows, assign i ∈ groups)
    (apart : ∀ i ∈ rows, ∀ j ∈ rows, i ≠ j → assign i ≠ assign j) :
    rows.card ≤ groups.card := by
  classical
  have sub : rows.image assign ⊆ groups := by
    intro a ha
    obtain ⟨i,hi,rfl⟩ := mem_image.mp ha
    exact useGroup i hi
  have h : Set.InjOn assign ↑rows := by
    intro i hi j hj same
    by_contra diff
    exact apart i hi j hj diff same
  simpa only [card_image_of_injOn h] using card_le_card sub

#print axioms spareOne
#print axioms paid
#print axioms extrapolate
#print axioms emptyPrice
#print axioms pairSlack
#print axioms pairOutside
#print axioms inheritZero
#print axioms removeOffset
#print axioms zeroShift
#print axioms direct
#print axioms common
#print axioms groupCount
end LocalApex.Threshold
