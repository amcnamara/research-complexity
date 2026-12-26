import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! A refinement is a conjunction of required presences and absences.
Even a row whose singleton tests vanish may still test a double.
At most one star of pairs is needed per row for this exception. -/

namespace Trace
open Finset
variable {H : Type*} [DecidableEq H]

def good (P N S : Finset H) : Bool := decide (P ⊆ S ∧ Disjoint N S)

noncomputable def bit (x : Bool) : ℝ := if x then 1 else 0

noncomputable def dist (x y : Bool) : ℝ := |bit x - bit y|

noncomputable def resolve (P N : Finset H) (s t : H) :=
  (bit (good P N {s}) + bit (good P N {t}))/2 - bit (good P N {s,t})

private theorem ideal (u v : Bool) :
    (bit u + bit v)/2 - bit (u && v) = dist u v / 2 := by
  cases u <;> cases v <;> norm_num [dist, bit]

private theorem stability (u v a b : Bool) :
    |dist u v - dist a b| ≤ dist u a + dist v b := by
  unfold dist
  refine (abs_abs_sub_abs_le _ _).trans ?_
  rw [show bit u - bit v - (bit a - bit b) = (bit u-bit a)-(bit v-bit b) by ring]
  exact abs_sub _ _

/-- Exact reduction to the cut indicator, with an error supported on
pairs that contain one chosen positive literal. -/
theorem exception [Fintype H] (P N : Finset H) :
    ∃ e : H → ℝ, (∑ i, e i) ≤ 1 ∧
      ∀ s t : H, |resolve P N s t - dist (good P N {s}) (good P N {t})/2| ≤ e s + e t := by
  have err (s t : H) :
      resolve P N s t - dist (good P N {s}) (good P N {t})/2 =
      bit (good P N {s} && good P N {t}) - bit (good P N {s,t}) := by
    rw [← ideal, resolve]; ring
  by_cases hp : P = ∅
  · subst P
    refine ⟨fun _ => 0, by simp, fun s t => ?_⟩
    have eq : good ∅ N {s,t} = (good ∅ N {s} && good ∅ N {t}) := by
      simp [good, Finset.disjoint_insert_right]
    rw [err, eq]
    simp
  obtain ⟨u, hu⟩ := nonempty_iff_ne_empty.mpr hp
  refine ⟨fun i => if u = i then 1 else 0, by simp, fun s t => ?_⟩
  rw [err]
  by_cases contain : u = s ∨ u = t
  · have low : (1:ℝ) ≤ (if u = s then 1 else 0) + (if u = t then 1 else 0) := by
      split_ifs <;> norm_num
      tauto
    refine le_trans ?_ low
    generalize (good P N {s} && good P N {t}) = x
    generalize good P N {s,t} = y
    cases x <;> cases y <;> norm_num [bit]
  · obtain ⟨hs, ht⟩ := not_or.mp contain
    have h1 : ¬P ⊆ {s} := fun h => hs (mem_singleton.mp (h hu))
    have h2 : ¬P ⊆ {s,t} := fun h => contain (by simpa using h hu)
    simp [good, h1, h2, hs, ht, bit]

/-- Compress all errors to a single budget on the holes. σ is any
chosen common sign pattern. -/
theorem charge [Fintype H] (P N : Finset H) (σ : H → Bool) :
    ∃ a : H → ℝ,
      (∑ i, a i) ≤ 1 + (∑ i, dist (good P N {i}) (σ i))/2 ∧
      ∀ s t, |resolve P N s t - dist (σ s) (σ t)/2| ≤ a s + a t := by
  obtain ⟨e, he, ht⟩ := exception P N
  refine ⟨fun i => e i + dist (good P N {i}) (σ i)/2, ?_, fun s t => ?_⟩
  · rw [sum_add_distrib, ← Finset.sum_div]
    exact add_le_add he le_rfl
  let x := good P N {s}
  let y := good P N {t}
  have h1 := stability x y (σ s) (σ t)
  have h2 := ht s t
  have h3 := abs_sub_le (resolve P N s t) (dist x y/2) (dist (σ s) (σ t)/2)
  rw [← sub_div, abs_div, abs_of_pos (by norm_num : (0:ℝ) < 2)] at h3
  dsimp [x, y] at h1 h3
  linarith only [h1, h2, h3]

/-- A bound on every ordered pair, including repeats. Half the result
suffices for symmetric errors with zero diagonal. -/
theorem aggregate [Fintype H] (P N : Finset H) (σ : H → Bool) :
    (∑ s, ∑ t, |resolve P N s t - dist (σ s) (σ t)/2|) ≤
    2*Fintype.card H*(1 + (∑ i, dist (good P N {i}) (σ i))/2) := by
  obtain ⟨a, ha, ht⟩ := charge P N σ
  refine (sum_le_sum fun s _ => sum_le_sum fun t _ => ht s t).trans ?_
  simp only [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum]
  linarith only [mul_le_mul_of_nonneg_left ha (Nat.cast_nonneg (α := ℝ) (Fintype.card H))]

#print axioms exception
#print axioms charge
#print axioms aggregate

end Trace
