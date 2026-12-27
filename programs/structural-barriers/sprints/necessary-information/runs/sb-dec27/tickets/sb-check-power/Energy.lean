import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A backward choice of weights for the alternating forecasts.
E j is the squared norm of forecast j+1. d j is the norm of
the improvement in projecting the old forecast j. -/

namespace PowerCheck
open Finset

def Bounded (n : ℕ) (E : ℕ → ℝ) := ∀ j < n, 0 ≤ E j ∧ E j ≤ 1
def Step (n : ℕ) (E E' d : ℕ → ℝ) :=
  ∀ j < n, (d j)^2 ≤ E' j - E j + 2 * ∑ i ∈ range j, d i

private lemma absorb (A ε : ℝ) (pos : 0 < ε) (x : ℝ) :
    x^2 + A*x ≤ (1+A^2/(2*ε))*x^2 + ε/2 := by
  have h : A*x ≤ A^2/(2*ε)*x^2 + ε/2 := by
    rw [div_mul_eq_mul_div, ← sub_le_iff_le_add, le_div_iff₀ (by positivity)]
    linarith only [sq_nonneg (A*x-ε)]
  linarith only [h]

private lemma combine (s a x b c u v w A ε : ℝ)
    (early : s+(A+2*w)*a ≤ v-u+ε/2)
    (later : w*x^2 ≤ w*(c-b+2*a)) (cost : x^2+A*x ≤ w*x^2+ε/2) :
    s+x^2+A*(a+x) ≤ v+w*c-(u+w*b)+ε := by
  linarith only [early,later,cost]

/-- Weight early energies enough to absorb every later error term.
The potential is chosen uniformly over all admissible steps. -/
theorem potential (n : ℕ) (A ε : ℝ) (pos : 0 < ε) :
    ∃ (B : ℝ) (Φ : (ℕ → ℝ) → ℝ),
      (∀ E, Bounded n E → 0 ≤ Φ E ∧ Φ E ≤ B) ∧
      ∀ E E' d, Step n E E' d →
        (∑ i ∈ range n, (d i)^2) + A * (∑ i ∈ range n, d i) ≤ Φ E' - Φ E + ε := by
  induction n generalizing A ε with
  | zero =>
    refine ⟨0,fun _ => 0,fun _ _ => ⟨le_rfl,le_rfl⟩,?_⟩
    intro E E' d _
    simpa using pos.le
  | succ n ih =>
    let w := 1 + A^2/(2*ε)
    have hw : 0 ≤ w := by unfold w; positivity
    obtain ⟨B,Φ,bound,prior⟩ := ih (A+2*w) (ε/2) (by positivity)
    refine ⟨B+w,fun E => Φ E + w * E n,?_,?_⟩
    · intro E h
      obtain ⟨lo,hi⟩ := bound E (fun j hj => h j (by omega))
      obtain ⟨a,b⟩ := h n (by omega)
      exact ⟨add_nonneg lo (mul_nonneg hw a),add_le_add hi (mul_le_of_le_one_right hw b)⟩
    intro E E' d h
    have before := prior E E' d (fun j hj => h j (by omega))
    have here := mul_le_mul_of_nonneg_left (h n (by omega)) hw
    have cost : (d n)^2 + A*d n ≤ w*(d n)^2 + ε/2 := absorb A ε pos _
    dsimp only
    rw [sum_range_succ,sum_range_succ]
    exact combine _ _ _ _ _ _ _ _ _ _ before here cost

/-- The bound on the first quiet stage is independent of the
underlying law, dimension and the choice of extension precisions. -/
theorem stop (n : ℕ) (δ : ℝ) (pos : 0 < δ) :
    ∃ M : ℕ, ∀ (E d : ℕ → ℕ → ℝ),
      (∀ t ≤ M, Bounded n (E t)) →
      (∀ t < M, Step n (E t) (E (t+1)) (d t)) →
      ∃ t < M, ∑ i ∈ range n, (d t i)^2 ≤ δ := by
  obtain ⟨B,Φ,bound,step⟩ := potential n 0 (δ/2) (by positivity)
  obtain ⟨M,large⟩ := exists_nat_gt (B / (δ/2))
  rw [div_lt_iff₀ (by positivity)] at large
  refine ⟨M,?_⟩
  intro E d valid move
  by_contra! fail
  have grows : ∀ t ≤ M, (t : ℝ) * (δ/2) ≤ Φ (E t) := by
    intro t
    induction t with
    | zero =>
      intro h
      simpa only [Nat.cast_zero,zero_mul] using (bound _ (valid 0 h)).1
    | succ t ih =>
      intro h
      have gain := step (E t) (E (t+1)) (d t) (move t h)
      rw [Nat.cast_succ]
      linarith only [gain,ih (by omega),fail t h]
  exact (not_le.mpr large) ((grows M le_rfl).trans (bound _ (valid M le_rfl)).2)

#print axioms potential
#print axioms stop
end PowerCheck
