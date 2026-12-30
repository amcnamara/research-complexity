import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedLayers

/-- One list of row groups and tags works for all first-layer pairs.
    K is the common reciprocal upper bound on each exceptional fraction. -/
theorem avoid {I Ω : Type*} [Fintype Ω] [DecidableEq Ω] [Nonempty Ω]
    (pairs : Finset I) (bad : I → Finset Ω) (K : ℕ)
    (small : ∀ i ∈ pairs, (bad i).card * K ≤ Fintype.card Ω)
    (budget : pairs.card < K) :
    ∃ w : Ω, ∀ i ∈ pairs, w ∉ bad i := by
  classical
  by_contra! fail
  have all : (Finset.univ : Finset Ω) ⊆ pairs.biUnion bad := by
    intro w _
    obtain ⟨i,hi,hbad⟩ := fail w
    exact Finset.mem_biUnion.mpr ⟨i,hi,hbad⟩
  have bound : Fintype.card Ω ≤ ∑ i ∈ pairs, (bad i).card := by
    rw [← Finset.card_univ]
    exact (Finset.card_le_card all).trans Finset.card_biUnion_le
  have h := Nat.mul_le_mul_right K bound
  rw [Finset.sum_mul] at h
  have b := h.trans (Finset.sum_le_sum small)
  rw [Finset.sum_const, smul_eq_mul, Nat.mul_comm (Fintype.card Ω)] at b
  exact (Nat.not_le_of_gt (Nat.mul_lt_mul_of_pos_right budget Fintype.card_pos)) b

/-- For a nonzero change of weight each right tag is prescribed uniquely. -/
theorem pinned (a t u y : ℝ) (ha : a ≠ 0) (h : y = a*t) (k : y = a*u) :
    t = u := mul_left_cancel₀ ha (h.symm.trans k)

/-- An exposed copy with zero weight change determines the row support. -/
theorem support (x y : ℝ) (h : x+y = 0) : x ≠ 0 ↔ y ≠ 0 := by
  constructor <;> intro h1 h2 <;> apply h1 <;> linarith

/-- Along a line of nonmixed variations each forbidden equality has
    at most one parameter, including arbitrary fixed mixed offsets. -/
theorem singleTie (a b u v t r : ℝ) (ne : a ≠ b)
    (h : t*a+u = t*b+v) (k : r*a+u = r*b+v) : t = r := by
  have e : (t-r)*(a-b) = 0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_right (sub_ne_zero.mpr ne))

/-- Factoring out the same nonmixed derivative leaves a mixed maximum.
    The equality is valid for every scale in a sequence of difference quotients. -/
theorem tied (a u v : ℝ) : max (a+u) (a+v) = a + max u v := by
  rcases le_total u v with h|h
  · rw [max_eq_right (add_le_add_left h a), max_eq_right h]
  · rw [max_eq_left (add_le_add_left h a), max_eq_left h]

/-- A finite support with opposite values on opposite prices has a
    constant reading on all its points. -/
theorem constantReading (a x : ℝ) (upper : x ≤ a) (lower : -x ≤ -a) :
    x = a := by linarith

def kept (m c : ℕ) : ℕ → ℕ
  | 0 => m
  | d+1 => kept m c d / c

/-- Repeated projections do not need an extra loss for rounding. -/
theorem keptSize (m c d : ℕ) : kept m c d = m / c^d := by
  induction d with
  | zero => simp [kept]
  | succ d ih => rw [kept, ih, Nat.div_div_eq_div_mul, pow_succ]

#print axioms avoid
#print axioms pinned
#print axioms support
#print axioms singleTie
#print axioms tied
#print axioms constantReading
#print axioms keptSize
end MixedLayers
