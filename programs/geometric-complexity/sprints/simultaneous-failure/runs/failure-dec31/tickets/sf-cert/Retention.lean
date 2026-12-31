import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.BigOperators.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Charges for products disappearing on retained columns. -/

namespace Retention
open Finset
abbrev Table (I J : Type) := I → J → ℝ
abbrev Test (I J : Type) := Table I J →ₗ[ℝ] ℝ
variable {I J : Type}
def prodTable (u : I → ℝ) (v : J → ℝ) : Table I J := fun i j => u i * v j

/-- A product surviving in a retained column cannot meet a tight row. -/
theorem cross (A : Table I J) (T : Set J) (u : I → ℝ) (v : J → ℝ)
    (hu : 0 ≤ u) (ha : prodTable u v ≤ A)
    (i : I) (hi : ∀ j ∈ T, A i j = 0)
    (hs : ∃ k, ∃ j ∈ T, 0 < prodTable u v k j) : u i = 0 := by
  obtain ⟨k, j, hj, h⟩ := hs
  have hj' : 0 < v j := pos_of_mul_pos_right h (hu k)
  exact le_antisymm (le_of_mul_le_mul_right
    (by rw [zero_mul, ← hi j hj]; exact ha i j) hj') (hu i)

/-- A common step size suffices for all rows at one anchor column. -/
theorem small (s : Finset I) (u a : I → ℝ) (hu : 0 ≤ u) (ha : 0 ≤ a)
    (hp : ∀ i, 0 < u i → 0 < a i) :
    ∃ d : ℝ, 0 < d ∧ ∀ i ∈ s, u i * d ≤ a i := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨1, one_pos, by simp⟩
  | @insert i s _ ih =>
    obtain ⟨d, hd, h⟩ := ih
    have hx : ∃ x : ℝ, 0 < x ∧ u i * x ≤ a i := by
      rcases (hu i).eq_or_lt with he | hpos
      · exact ⟨1, one_pos, by rw [mul_one, ← he]; exact ha i⟩
      · exact ⟨a i / u i, div_pos (hp i hpos) hpos,
          by rw [mul_div_cancel₀ _ hpos.ne']⟩
    obtain ⟨x, hx, hx'⟩ := hx
    refine ⟨min d x, lt_min hd hx, ?_⟩
    intro k hk
    rcases mem_insert.mp hk with rfl | hk'
    · exact le_trans (mul_le_mul_of_nonneg_left (min_le_right d x) (hu k)) hx'
    · exact le_trans (mul_le_mul_of_nonneg_left (min_le_left d x) (hu k)) (h k hk')

theorem atZero (x y b d : ℝ) (hd : 0 < d)
    (h : ∀ t : ℝ, 0 < t → t ≤ d → x + t * y ≤ b) : x ≤ b := by
  by_contra! he
  by_cases hy : y < 0
  · let t := min d ((x - b) / (-y) / 2)
    have ht : 0 < t := lt_min hd (half_pos (div_pos (sub_pos.mpr he) (neg_pos.mpr hy)))
    have h1 := h t ht (min_le_left _ _)
    have h2 : (2 * t) * -y ≤ x - b := by
      apply (le_div_iff₀ (neg_pos.mpr hy)).mp
      linarith [show t ≤ (x - b) / (-y) / 2 from min_le_right _ _]
    linarith
  · linarith [h d hd le_rfl, mul_nonneg hd.le (le_of_not_gt hy)]

/-- Even a product that currently misses the anchor obeys the
    survivor budget if every active row has room there. -/
theorem anchor [Fintype I] (A : Table I J) (w : J) (L : Test I J) (b : ℝ)
    (hA : 0 ≤ A) (hb : 0 ≤ b)
    (pay : ∀ u v, 0 ≤ u → 0 ≤ v → prodTable u v ≤ A →
      (∃ i, 0 < prodTable u v i w) → L (prodTable u v) ≤ b)
    (u : I → ℝ) (v : J → ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) (cap : prodTable u v ≤ A)
    (room : ∀ i, 0 < u i → 0 < A i w) : L (prodTable u v) ≤ b := by
  classical
  by_cases pos : ∃ i, 0 < u i
  · obtain ⟨i, hi⟩ := pos
    rcases (hv w).eq_or_lt with hw | hw
    · change (0 : ℝ) = v w at hw
      obtain ⟨d, hd, h⟩ := small univ u (fun k => A k w) hu (fun k => hA k w) room
      let e : J → ℝ := fun j => if j = w then 1 else 0
      apply atZero _ (L (prodTable u e)) _ d hd
      intro t ht ht'
      let z : J → ℝ := v + t • e
      have hz (j : J) : z j = v j + t * e j := rfl
      have hn : 0 ≤ z := by
        intro j
        change 0 ≤ z j
        rw [hz]
        exact add_nonneg (hv j) (mul_nonneg ht.le (by by_cases h' : j = w <;> simp [e, h']))
      have hc : prodTable u z ≤ A := by
        intro k j
        change u k * z j ≤ A k j
        by_cases he : j = w
        · subst j
          rw [hz, ← hw]
          simp only [e, ↓reduceIte, mul_one, zero_add]
          exact le_trans (mul_le_mul_of_nonneg_left ht' (hu k)) (h k (mem_univ k))
        · simpa [hz, e, he, prodTable] using (show u k * v j ≤ A k j from cap k j)
      have hp : 0 < prodTable u z i w :=
        mul_pos hi (by simp [hz, e, ← hw, ht])
      have hpay := pay _ _ hu hn hc ⟨i, hp⟩
      have heq : prodTable u z = prodTable u v + t • prodTable u e := by
        funext k j
        change u k * z j = u k * v j + t * (u k * e j)
        rw [hz, mul_add, mul_left_comm (u k) t]
      rwa [heq, map_add, map_smul, smul_eq_mul] at hpay
    · exact pay _ _ hu hv cap ⟨i, mul_pos hi hw⟩
  · have he : prodTable u v = 0 := by
      funext i j
      have h0 := le_antisymm (le_of_not_gt (fun hi => pos ⟨i, hi⟩)) (hu i)
      exact (congrArg (fun x => x * v j) h0).trans (zero_mul _)
    rwa [he, map_zero]

/-- If the rows in a block can be isolated by columns, one unit per
    such row is attained by testing the diagonal ratios. -/
theorem diagonal [Fintype I] (A : Table I J) (c : I → J)
    (pos : ∀ i, 0 < A i (c i)) (off : ∀ i k, i ≠ k → A i (c k) = 0)
    (u : I → ℝ) (v : J → ℝ) (hu : 0 ≤ u)
    (ha : prodTable u v ≤ A) :
    (∑ i, prodTable u v i (c i) / A i (c i)) ≤ 1 := by
  classical
  by_cases hit : ∃ k, 0 < prodTable u v k (c k)
  · obtain ⟨k, hk⟩ := hit
    rw [sum_eq_single k]
    · exact (div_le_one (pos k)).mpr (ha k (c k))
    · intro i _ hne
      have h0 := cross A {c k} u v hu ha i
        (by intro j hj; rw [Set.mem_singleton_iff.mp hj]; exact off i k hne)
        ⟨k, c k, Set.mem_singleton _, hk⟩
      simp [prodTable, h0]
    · simp
  · apply le_trans _ zero_le_one
    apply sum_nonpos
    exact fun i _ => div_nonpos_of_nonpos_of_nonneg
      (le_of_not_gt (fun h => hit ⟨i, h⟩)) (pos i).le

/-- Accounting for singly challenged rows, with arbitrary law of losses. -/
theorem rows [Fintype I] [DecidableEq I] (A : Table I J) (L : Test I J)
    (R : I → Table I J) (p : I → ℝ)
    (split : ∀ i j k, R i j k = if i = j then A j k else 0)
    (cap : ∀ i, L (R i) ≤ p i) : L A ≤ ∑ i, p i := by
  classical
  have h : (∑ i, R i) = A := by
    funext j k
    simp [sum_apply, split]
  rw [← h, map_sum]
  exact sum_le_sum (fun i _ => cap i)

/-- Width accounting after challenging exceptional rows separately. -/
theorem width (exc rest t cost beta r score : ℝ) (hb : 0 ≤ beta)
    (rows : exc ≤ beta * cost + t) (block : rest ≤ beta * score)
    (room : score + cost ≤ r) : exc + rest - beta * r ≤ t := by
  linarith [mul_le_mul_of_nonneg_left room hb]

#print axioms cross
#print axioms anchor
#print axioms diagonal
#print axioms rows
#print axioms width
end Retention
