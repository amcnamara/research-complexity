import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Two checks on the supplied-lift obstruction. u₀ and v₀ bound the
amounts from below, r and s bound unused capacities from below.
All bounds may depend on the retained columns. -/

namespace SegmentCheck

def Allowed (K u₀ v₀ r s x u v : ℝ) :=
  u₀ ≤ u ∧ r ≤ x-u ∧ v₀ ≤ v ∧ s ≤ K-x-v

theorem interval {K u₀ v₀ r s a b x u v ua va ub vb : ℝ}
    (first : Allowed K u₀ v₀ r s a ua va)
    (last : Allowed K u₀ v₀ r s b ub vb)
    (here : Allowed K u₀ v₀ r s x u v) :
    Allowed K u₀ v₀ r s x u₀ v₀ ∧
    Allowed K u₀ v₀ r s x (x-r) (K-x-s) ∧
    b-a ≤ (x-r-u + (K-x-s-v)) + (u-u₀ + (v-v₀)) := by
  unfold Allowed at *
  rcases first with ⟨f,g,_,_⟩
  rcases last with ⟨_,_,l,m⟩
  rcases here with ⟨i,j,k,h⟩
  refine ⟨⟨le_rfl, ?_, le_rfl, ?_⟩, ⟨?_, ?_, ?_, ?_⟩, ?_⟩ <;> linarith

/-- At a single common column, prices of opposite normalized slopes
force one support deficit to exceed δ. -/
theorem clash {K u₀ v₀ r s a b x u v ua va ub vb c d t δ A B : ℝ}
    (first : Allowed K u₀ v₀ r s a ua va)
    (last : Allowed K u₀ v₀ r s b ub vb)
    (here : Allowed K u₀ v₀ r s x u v)
    (distance : 1 ≤ b-a) (amp : 0 ≤ t) (large : 2*δ < t)
    (up : t ≤ c) (down : t ≤ -d)
    (support₁ : ∀ w z, Allowed K u₀ v₀ r s x w z → c*(w-u+(z-v)) ≤ A)
    (support₂ : ∀ w z, Allowed K u₀ v₀ r s x w z → d*(w-u+(z-v)) ≤ B) :
    δ < A ∨ δ < B := by
  obtain ⟨lo,hi,span⟩ := interval first last here
  have hl := support₂ _ _ lo
  have hh := support₁ _ _ hi
  rcases here with ⟨i,j,k,h⟩
  have q := mul_le_mul_of_nonneg_right up (show 0 ≤ x-r-u+(K-x-s-v) by linarith)
  have p := mul_le_mul_of_nonneg_right down (show 0 ≤ u-u₀+(v-v₀) by linarith)
  have e := mul_le_mul_of_nonneg_left (distance.trans span) amp
  by_contra! bad
  linarith only [hl, hh, p, q, e, large, bad.1, bad.2]

/-- If a strict majority of cells in every horizontal and vertical line
is active in that line, some cell is active for both lines. -/
theorem grid {n : ℕ} (H V : Fin n → Fin n → ℝ) (positive : 0 < n)
    (rows : ∀ i, (n:ℝ)/2 < ∑ j, H i j)
    (cols : ∀ j, (n:ℝ)/2 < ∑ i, V i j) :
    ∃ i j, 1 < H i j + V i j := by
  by_contra! le
  have hs := Finset.sum_lt_sum_of_nonempty (Finset.univ_nonempty_iff.mpr
    (Fin.pos_iff_nonempty.mp positive)) (fun i _ => rows i)
  have vs := Finset.sum_lt_sum_of_nonempty (Finset.univ_nonempty_iff.mpr
    (Fin.pos_iff_nonempty.mp positive)) (fun j _ => cols j)
  have total := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    Finset.sum_le_sum (s := Finset.univ) fun j _ => le i j
  rw [Finset.sum_comm (f := fun j i => V i j)] at vs
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul] at hs vs total
  linarith only [hs, vs, total]

#print axioms interval
#print axioms clash
#print axioms grid

end SegmentCheck
