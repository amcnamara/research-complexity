import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Exact signs for packed integer vectors. The packed array is divided
   by the radix to the full block count, so omitted zero suffixes cost
   no special case. The input to this lemma is a successful trace. -/
namespace GridRadix
open Finset

def Same (a b : ℝ) : Prop :=
  (a < 0 ↔ b < 0) ∧ (a = 0 ↔ b = 0) ∧ (0 < a ↔ 0 < b)

theorem step {s q L x e a u : ℝ} {z : ℤ}
    (hs : 0 < s) (hq : 0 < q) (hl : 0 < L)
    (old : q*x = s*(z : ℝ) + e) (small : 4*|e| ≤ s)
    (pack : L*a = (z : ℝ) + u) (tail : 4*|u| ≤ 1)
    (ih : Same e u) : Same x a := by
  have e1 := le_abs_self e
  have e2 := neg_le_abs e
  have u1 := le_abs_self u
  have u2 := neg_le_abs u
  rcases lt_trichotomy z 0 with neg | zero | pos
  · have zn : (z : ℝ) ≤ -1 := by exact_mod_cast (show z ≤ -1 by omega)
    have xn : x < 0 := neg_of_mul_neg_right
      (show q*x < 0 by nlinarith [mul_le_mul_of_nonneg_left zn hs.le]) hq.le
    have an : a < 0 := neg_of_mul_neg_right (show L*a < 0 by linarith) hl.le
    simp [Same, xn, an, xn.ne, an.ne, not_lt_of_ge xn.le, not_lt_of_ge an.le]
  · subst z
    simp only [Int.cast_zero, mul_zero, zero_add] at old pack
    rw [← old, ← pack] at ih
    have lower (c y : ℝ) (hc : 0 < c) : c*y < 0 ↔ y < 0 :=
      ⟨fun h => neg_of_mul_neg_right h hc.le, mul_neg_of_pos_of_neg hc⟩
    simpa [Same, lower q x hq, lower L a hl,
      mul_pos_iff_of_pos_left hq, mul_pos_iff_of_pos_left hl, hq.ne', hl.ne'] using ih
  · have zp : (1 : ℝ) ≤ z := by exact_mod_cast (show 1 ≤ z by omega)
    have xp : 0 < x := pos_of_mul_pos_right
      (show 0 < q*x by nlinarith [mul_le_mul_of_nonneg_left zp hs.le]) hq.le
    have ap : 0 < a := pos_of_mul_pos_right (show 0 < L*a by linarith) hl.le
    simp [Same, xp, ap, xp.ne', ap.ne', not_lt_of_ge xp.le, not_lt_of_ge ap.le]

variable {I : Type*}

/-- One step takes the integer block v with the most significant
    remaining digits. At termination both residuals are zero. -/
inductive Trace (H U L : ℝ) : (I → ℝ) → (I → ℝ) → Prop
  | stop : Trace H U L 0 0
  | next {x e a u : I → ℝ} {q s : ℝ} (v : I → ℤ)
      (hs : 0 < s) (hq : 0 < q)
      (rule : ∀ i, q*x i = s*(v i : ℝ) + e i)
      (small : ∀ i, H*(4*|e i|) ≤ s)
      (digit : ∀ i, |(v i : ℝ)| ≤ U)
      (pack : ∀ i, L*a i = (v i : ℝ) + u i)
      (rest : Trace H U L e u) : Trace H U L x a

variable [Fintype I]

noncomputable def test (b : I → ℤ) (x : I → ℝ) : ℝ := ∑ i, (b i : ℝ)*x i

theorem dotBound (b : I → ℤ) (x : I → ℝ) {H C : ℝ}
    (mass : ∑ i, |(b i : ℝ)| ≤ H) (hc : 0 ≤ C) (hx : ∀ i, |x i| ≤ C) :
    |test b x| ≤ H*C := by
  apply (abs_sum_le_sum_abs _ _).trans
  calc
    _ ≤ ∑ i, |(b i : ℝ)| * C := sum_le_sum fun i _ => by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (hx i) (abs_nonneg _)
    _ ≤ _ := by rw [← sum_mul]; exact mul_le_mul_of_nonneg_right mass hc

theorem exactSigns {H U L : ℝ} {x a : I → ℝ}
    (hh : 0 < H) (hu : 0 ≤ U) (radix : 4*H*U+2 ≤ L)
    (tr : Trace H U L x a) (b : I → ℤ) (mass : ∑ i, |(b i : ℝ)| ≤ H) :
    Same (test b x) (test b a) ∧ 4*|test b a| ≤ 1 := by
  have hl : 0 < L := by nlinarith [mul_nonneg hh.le hu]
  induction tr with
  | stop => simp [test, Same]
  | @next x e a u q s v hs hq rule small digit pack _ ih =>
    let z := ∑ i, b i * v i
    have zi : (z : ℝ) = test b (fun i => (v i : ℝ)) := by
      simp [z,test]
    have zb : |(z : ℝ)| ≤ H*U := zi ▸ dotBound b _ mass hu digit
    have old : q * test b x = s * (z : ℝ) + test b e := by
      rw [zi]
      unfold test
      rw [mul_sum, mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      rw [mul_left_comm q, rule]
      ring
    have pk : L * test b a = (z : ℝ) + test b u := by
      rw [zi]
      unfold test
      rw [mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      rw [mul_left_comm L, pack, mul_add]
    have er : 4*|test b e| ≤ s := by
      have hp : 0 < 4*H := by linarith
      have h : ∀ i, |e i| ≤ s/(4*H) := fun i => (le_div_iff₀ hp).mpr (by linarith [small i])
      have t := dotBound b e mass (div_nonneg hs.le hp.le) h
      rw [← mul_div_assoc, le_div_iff₀ hp] at t
      apply le_of_mul_le_mul_left _ hh
      linarith
    refine ⟨step hs hq hl old er pk ih.2 ih.1, ?_⟩
    have cap := abs_add_le (z : ℝ) (test b u)
    rw [← pk, abs_mul, abs_of_pos hl] at cap
    apply le_of_mul_le_mul_left _ hl
    linarith [ih.2]

#print axioms exactSigns
end GridRadix
