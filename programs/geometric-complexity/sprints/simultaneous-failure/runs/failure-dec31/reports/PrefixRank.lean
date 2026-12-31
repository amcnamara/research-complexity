import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local steps in the prefix rank bound. The probabilistic coupling
and the application to the two polytopes are separate hand arguments. -/
namespace PrefixRank

theorem fair_step (start left right : ℝ) (hl : left ≤ start) (hr : right ≤ start)
    (hf : left ≤ start/2 ∨ right ≤ start/2) :
    (4/3:ℝ) * ((left+right)/2) ≤ start := by
  rcases hf with h|h <;> linarith

theorem restrict_failure {α : Type} {U V W : Set α} (h : ¬ U ⊆ W)
    (hsub : V ⊆ W) : ¬ U ⊆ V := by
  intro hh
  exact h (Set.Subset.trans hh hsub)

theorem trial {α : Type} {A B U V : Set α} (hab : A ⊆ V) (h : ¬ U ⊆ V)
    (cover : U ⊆ A ∪ B) : ¬ B ⊆ V := by
  intro hb
  apply h
  intro u hu
  rcases cover hu with ha|h'
  · exact hab ha
  · exact hb h'

theorem moment_base : (2:ℝ) ≤ (4/3:ℝ)^3 := by norm_num

theorem one_plus (n : ℕ) : n + 1 ≤ 2^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [pow_succ]
    omega

theorem retained_moment (n : ℕ) : 1+n*2^n ≤ 2^(2*n) := by
  have ht := one_plus n
  have hh := Nat.mul_le_mul_right (2^n) ht
  rw [Nat.add_mul, one_mul] at hh
  rw [two_mul, pow_add]
  omega

theorem cap (n p e : ℝ) (hn : 1 ≤ n) (he : e ≤ 6*n)
    (h : p ≤ 1+4*e) : p ≤ 25*n := by linarith

theorem centered (a b c d w z : ℝ) :
    ((a+w)-(b+w))-((c+z)-(d+z)) = a-b-c+d := by ring

theorem charge (s r target C : ℝ) (hc : 0 < C)
    (h : target ≤ 25*r) (h' : r ≤ C*s) : target / (25*C) ≤ s := by
  apply (div_le_iff₀ (by positivity : 0 < 25*C)).2
  linarith

end PrefixRank
#print axioms PrefixRank.fair_step
#print axioms PrefixRank.restrict_failure
#print axioms PrefixRank.trial
#print axioms PrefixRank.moment_base
#print axioms PrefixRank.one_plus
#print axioms PrefixRank.retained_moment
#print axioms PrefixRank.cap
#print axioms PrefixRank.centered
#print axioms PrefixRank.charge
