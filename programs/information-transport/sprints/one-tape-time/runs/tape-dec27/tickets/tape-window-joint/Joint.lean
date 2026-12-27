import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A tagged word is the input together with the partition. It is determined
by the observed record and the tuple of independently replaceable parts.
The only size hypothesis needed for the lower estimate is that each record
covers at least as many tuples as there are tagged words paired with it.
Finite supports exclude zero marginal masses. All logarithms here are natural.
-/

namespace JointWindow

noncomputable section
open Finset Real
variable {A R : Type} [Fintype A] [Fintype R]

def left (p : A → R → ℝ) (a : A) := ∑ r, p a r
def right (p : A → R → ℝ) (r : R) := ∑ a, p a r

def entropy {I : Type} [Fintype I] (q : I → ℝ) := ∑ i, q i * (-log (q i))

theorem mass_right (p : A → R → ℝ) (hp : ∑ a, left p a = 1) :
    ∑ r, right p r = 1 := by
  unfold right
  rw [sum_comm]
  exact hp

/-- Exponential moment bound for any subprobability description weights. -/
theorem kraft (p : A → R → ℝ) (m w : R → ℝ)
    (hn : ∀ a r, 0 ≤ p a r) (hl : ∀ a, 0 < left p a)
    (hm : ∀ r, 0 < m r)
    (hc : ∀ r, ((univ.filter fun a => 0 < p a r).card : ℝ) ≤ m r)
    (hw : ∀ r, 0 < w r) (hs : ∑ r, w r ≤ 1) :
    ∑ a, ∑ r, p a r * (w r / (m r * left p a)) ≤ 1 := by
  rw [sum_comm]
  apply le_trans _ hs
  refine sum_le_sum fun r _ => ?_
  let s := univ.filter fun a => 0 < p a r
  calc
    _ = ∑ a ∈ s, p a r * (w r / (m r * left p a)) := by
      refine (sum_subset (filter_subset _ _) ?_).symm
      intro a ha h
      have he : p a r = 0 := le_antisymm
        (le_of_not_gt fun ha' => h (mem_filter.mpr ⟨ha, ha'⟩)) (hn a r)
      rw [he, zero_mul]
    _ ≤ ∑ _a ∈ s, w r / m r := by
      refine sum_le_sum fun a _ => ?_
      have hj : p a r ≤ left p a := single_le_sum (fun i _ => hn a i) (mem_univ r)
      have h0 := hl a
      have h1 := hm r
      have h2 := hw r
      rw [div_mul_eq_div_div, mul_div_assoc']
      exact (div_le_iff₀ h0).mpr (by
        rw [mul_comm (w r / m r)]
        exact mul_le_mul_of_nonneg_right hj (div_pos h2 h1).le)
    _ = (s.card : ℝ) * (w r / m r) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ m r * (w r / m r) := mul_le_mul_of_nonneg_right (hc r) (div_pos (hw r) (hm r)).le
    _ = w r := mul_div_cancel₀ _ (hm r).ne'

/-- Joint price lower bound. The record incurs log(1/w) nats. -/
theorem description (p : A → R → ℝ) (m w : R → ℝ)
    (hn : ∀ a r, 0 ≤ p a r) (ht : ∑ a, left p a = 1)
    (hl : ∀ a, 0 < left p a)
    (hm : ∀ r, 0 < m r)
    (hc : ∀ r, ((univ.filter fun a => 0 < p a r).card : ℝ) ≤ m r)
    (hw : ∀ r, 0 < w r) (hs : ∑ r, w r ≤ 1) :
    entropy (left p) ≤ ∑ r, right p r * (log (m r) - log (w r)) := by
  apply sub_nonpos.mp
  calc
    _ = (∑ a, ∑ r, p a r * (-log (left p a))) -
        (∑ a, ∑ r, p a r * (log (m r) - log (w r))) := by
      congr 1
      · simp only [entropy, left, sum_mul]
      · rw [sum_comm (s := (univ : Finset A)) (t := (univ : Finset R))]
        simp only [right, sum_mul]
    _ ≤ (∑ a, ∑ r, p a r * (w r / (m r * left p a))) - (∑ a, ∑ r, p a r) := by
      simp only [← sum_sub_distrib]
      refine sum_le_sum fun a _ => sum_le_sum fun r _ => ?_
      have h := log_le_sub_one_of_pos (div_pos (hw r) (mul_pos (hm r) (hl a)))
      rw [log_div (hw r).ne' (mul_pos (hm r) (hl a)).ne',
          log_mul (hm r).ne' (hl a).ne'] at h
      linarith only [mul_le_mul_of_nonneg_left h (hn a r)]
    _ ≤ 0 := sub_nonpos.mpr ((kraft p m w hn hl hm hc hw hs).trans_eq ht.symm)

/-- The joint entropy plus the expected log box size cannot exceed the log
of the total box size, including overlaps. -/
theorem volume (q m : R → ℝ) (hq : ∀ r, 0 < q r) (ht : ∑ r, q r = 1)
    (hm : ∀ r, 0 < m r) (hv : 0 < ∑ r, m r) :
    entropy q + (∑ r, q r * log (m r)) ≤ log (∑ r, m r) := by
  let v := ∑ r, m r
  have hv' : 0 < v := hv
  have single (r : R) :
      q r * (-log (q r)) + q r * log (m r) - q r * log v ≤ m r / v - q r := by
    have h := log_le_sub_one_of_pos (div_pos (div_pos (hm r) hv') (hq r))
    rw [log_div (div_pos (hm r) hv').ne' (hq r).ne',
        log_div (hm r).ne' hv'.ne'] at h
    have hh := mul_le_mul_of_nonneg_left h (hq r).le
    rw [mul_sub (q r) (_ / _) 1, mul_div_cancel₀ _ (hq r).ne'] at hh
    linarith only [hh]
  have h := sum_le_sum (s := univ) fun r _ => single r
  rw [sum_sub_distrib, sum_add_distrib, ← sum_mul, ht, one_mul,
      sum_sub_distrib, ht, ← sum_div, show (∑ r, m r) / v = 1 from div_self hv'.ne'] at h
  exact sub_nonpos.mp (h.trans_eq (sub_self _))

theorem sandwich (p : A → R → ℝ) (m : R → ℝ)
    (hn : ∀ a r, 0 ≤ p a r) (ht : ∑ a, left p a = 1)
    (hl : ∀ a, 0 < left p a) (hr : ∀ r, 0 < right p r)
    (hm : ∀ r, 0 < m r) (hv : 0 < ∑ r, m r)
    (hc : ∀ r, ((univ.filter fun a => 0 < p a r).card : ℝ) ≤ m r) :
    entropy (left p) ≤ entropy (right p) + (∑ r, right p r * log (m r)) ∧
    entropy (right p) + (∑ r, right p r * log (m r)) ≤ log (∑ r, m r) := by
  refine ⟨?_, volume (right p) m hr (mass_right p ht) hm hv⟩
  apply (description p m (right p) hn ht hl hm hc hr (mass_right p ht).le).trans_eq
  unfold entropy
  rw [← sum_add_distrib]
  exact sum_congr rfl fun _ _ => by ring

#print axioms kraft
#print axioms sandwich
end
end JointWindow
