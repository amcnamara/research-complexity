import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A binary trie splits by the lowest remaining digit.
    Its leaves are empty or singletons. At each split charge twice
    the number of indices in the smaller child. -/
namespace TapeSlack

open Real

private theorem split_le {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) :
    a * log a + b * log b + 2*a*log 2 ≤ (a+b) * log (a+b) := by
  rcases ha.eq_or_lt with h|h
  · subst a
    simp
  have hb : 0 < b := h.trans_le hab
  have hm : 0 ≤ (b-a)/b := div_nonneg (sub_nonneg.mpr hab) hb.le
  have hp : 0 ≤ a/b := by positivity
  have hw : a/b + (b-a)/b = 1 := by field_simp
  have x := Real.convexOn_mul_log.2
    (show a ∈ Set.Ici (0:ℝ) from ha)
    (show a+b ∈ Set.Ici (0:ℝ) from add_nonneg ha hb.le) hp hm hw
  have y := Real.convexOn_mul_log.2
    (show a ∈ Set.Ici (0:ℝ) from ha)
    (show a+b ∈ Set.Ici (0:ℝ) from add_nonneg ha hb.le) hm hp
    ((add_comm _ _).trans hw)
  simp only [smul_eq_mul] at x y
  rw [show a/b*a+(b-a)/b*(a+b)=b by field_simp; ring] at x
  rw [show (b-a)/b*a+a/b*(a+b)=2*a by field_simp; ring, Real.log_mul (by norm_num) h.ne'] at y
  have z := add_le_add x y
  have q : a/b * (a * log a) + (b-a)/b * ((a+b)*log (a+b)) +
      ((b-a)/b * (a * log a) + a/b * ((a+b)*log (a+b))) =
      a * log a + (a+b)*log (a+b) := by
    calc
      _ = (a/b + (b-a)/b) * (a * log a + (a+b)*log (a+b)) := by ring
      _ = _ := by rw [hw, one_mul]
  rw [q] at z
  linarith

private theorem split (a b : ℕ) :
    (a:ℝ)*log a + (b:ℝ)*log b + 2*(min a b:ℕ)*log 2 ≤
      ((a:ℝ)+b)*log ((a:ℝ)+b) := by
  rcases le_total a b with h|h
  · rw [min_eq_left h]
    exact split_le (by positivity) (by exact_mod_cast h)
  · rw [min_eq_right h, add_comm ((a:ℝ)*log a) _, add_comm (a:ℝ) (b:ℝ)]
    exact split_le (by positivity) (by exact_mod_cast h)

inductive Loss : ℕ → ℕ → Prop
  | empty : Loss 0 0
  | single : Loss 1 0
  | node {a b i j : ℕ} (x : Loss a i) (y : Loss b j) :
      Loss (a+b) (i+j+2*min a b)

theorem trie_bound {s d : ℕ} (h : Loss s d) : (d:ℝ)*log 2 ≤ (s:ℝ)*log s := by
  induction h with
  | empty => simp
  | single => simp
  | @node a b i j _ _ ha hb =>
    push_cast
    have hs := split a b
    push_cast at hs
    linarith

#print axioms trie_bound
end TapeSlack
