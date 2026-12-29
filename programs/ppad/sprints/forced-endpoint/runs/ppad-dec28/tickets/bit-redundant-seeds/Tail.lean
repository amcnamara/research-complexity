import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! The polynomial on a conditional red count and the mixed-pair estimate. -/
namespace Tail
open Finset
noncomputable section

/-- Two successive Chebyshev polynomials of the second kind, starting
at the constant polynomial and its zero predecessor. -/
def pair (t : ℝ) : ℕ → ℝ × ℝ
  | 0 => (1,0)
  | j+1 => (2*t*(pair t j).1 - (pair t j).2, (pair t j).1)

theorem normalized (m : ℕ) : pair 1 m = ((m:ℝ)+1,(m:ℝ)) := by
  induction m with
  | zero => simp [pair]
  | succ m ih =>
    rw [pair, ih, Nat.cast_succ]
    simp only [Prod.mk.injEq]
    exact ⟨by ring, trivial⟩

theorem invariant (m : ℕ) (t : ℝ) :
    (pair t m).1 ^ 2 - 2*t*(pair t m).1*(pair t m).2 + (pair t m).2 ^ 2 = 1 := by
  induction m with
  | zero => simp [pair]
  | succ m ih =>
    rw [pair, ← ih]
    simp only
    ring

theorem interval (m : ℕ) (t : ℝ) (lo : 0 ≤ t) (hi : t ≤ 1) :
    (1-t)*(pair t m).1 ^ 2 ≤ 1 := by
  nlinarith only [invariant m t, sq_nonneg ((pair t m).2 - t*(pair t m).1),
    mul_nonneg (mul_nonneg lo (sub_nonneg.mpr hi)) (sq_nonneg (pair t m).1)]

def res (m : ℕ) (H z : ℝ) : ℝ := ((pair (1-z/H) m).1 / (m+1))^2
def low (m : ℕ) (H z : ℝ) : ℝ := 1 - res m H z
def high (m : ℕ) (H z : ℝ) : ℝ := 1 + (z-1)*res m H z

theorem atZero (m : ℕ) (H : ℝ) : low m H 0 = 0 ∧ high m H 0 = 0 := by
  have h : (m:ℝ)+1 ≠ 0 := by positivity
  simp [low, high, res, normalized, div_self h]

theorem sandwich (m : ℕ) (H z : ℝ) (hz : 1 ≤ z) :
    low m H z ≤ 1 ∧ 1 ≤ high m H z := by
  have h : 0 ≤ res m H z := sq_nonneg _
  exact ⟨sub_le_self _ h, le_add_of_nonneg_right (mul_nonneg (sub_nonneg.mpr hz) h)⟩

theorem gap (m : ℕ) (H z : ℝ) (pos : 0 < H) (hz : 0 ≤ z) (le : z ≤ H)
    (small : 48*H ≤ ((m:ℝ)+1)^2) :
    high m H z - low m H z ≤ 1/48 := by
  have h := interval m (1-z/H) (sub_nonneg.mpr ((div_le_one pos).mpr le))
    (sub_le_self _ (div_nonneg hz pos.le))
  rw [sub_sub_cancel] at h
  have k : z*(pair (1-z/H) m).1 ^ 2 ≤ H := by
    rw [div_mul_eq_mul_div, div_le_iff₀ pos, one_mul] at h
    exact h
  unfold low high
  rw [show 1 + (z-1)*res m H z - (1 - res m H z) = z*res m H z by ring]
  unfold res
  rw [div_pow, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by norm_num)]
  linarith only [k, small]

/-- x and y are the conditional masses of success and of the large tail.
g is the success mass on the union of three exceptional sets. -/
theorem overlap (x y g δ a b c : ℝ) (gx : g ≤ x) (pg : 0 ≤ g)
    (py : 0 ≤ y) (pδ : 0 ≤ δ) (cover : g ≤ a+b+c)
    (u : δ*a ≤ y) (v : δ*b ≤ y) (w : δ*c ≤ y) : δ*g^2 ≤ 3*(x*y) := by
  have h : δ*g ≤ 3*y := by
    linarith only [mul_le_mul_of_nonneg_left cover pδ,u,v,w]
  nlinarith only [mul_le_mul_of_nonneg_right h pg, mul_le_mul_of_nonneg_right gx py]

theorem final {X : Type} [Fintype X] (p x y g : X → ℝ) (δ : ℝ)
    (pos : ∀ i, 0 ≤ p i) (norm : ∑ i, p i = 1) (pδ : 0 ≤ δ)
    (mass : 3/16 ≤ ∑ i, p i * g i)
    (hit : ∀ i, δ*(g i)^2 ≤ 3*(x i * y i)) :
    3/256*δ ≤ ∑ i, p i*(x i*y i) := by
  have lin (i : X) : δ*(2*(3/16)*g i-(3/16)^2) ≤ 3*(x i*y i) := by
    refine le_trans (mul_le_mul_of_nonneg_left ?_ pδ) (hit i)
    nlinarith only [sq_nonneg (g i-3/16)]
  have q : δ*(2*(3/16)*(∑ i, p i * g i)-(3/16)^2 * (∑ i, p i)) ≤
      3 * (∑ i, p i*(x i*y i)) := by
    rw [mul_sum, mul_sum, ← sum_sub_distrib, mul_sum, mul_sum]
    refine sum_le_sum fun i _ => ?_
    linarith only [mul_le_mul_of_nonneg_left (lin i) (pos i)]
  rw [norm] at q
  linarith only [q, mul_le_mul_of_nonneg_left mass pδ]

#print axioms normalized
#print axioms invariant
#print axioms interval
#print axioms atZero
#print axioms sandwich
#print axioms gap
#print axioms overlap
#print axioms final
end
end Tail
