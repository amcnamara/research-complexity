import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Union
import Mathlib.Tactic.Linarith

/-!
Two finite recurrences in dag.md and charge.md. The first checks the
accounting of the complement at every gate pointwise. The second bounds
a multiplicative moment when repeated locations are charged adaptively.
-/
namespace DenseCharge

open Finset

/-- For a fixed assignment each transition is either a summation weight or
the value on the sibling at the chosen product. "out" nodes have transition
row zero. The hypotheses give the forward value and reverse accumulation. -/
theorem cut_identity {G : Type*} [Fintype G] [DecidableEq G]
    (root : G) (out : Finset G) (f ctx : G → ℝ) (edge : G → G → ℝ)
    (hf : ∀ v, f v = (if v ∈ out then f v else 0) + ∑ u, edge v u * f u)
    (hc : ∀ u, ctx u = (if root = u then 1 else 0) + ∑ v, ctx v * edge v u) :
    f root = ∑ u ∈ out, ctx u * f u := by
  have h₁ : (∑ v, ctx v * f v) = (∑ u ∈ out, ctx u * f u) +
      ∑ v, ∑ u, ctx v * edge v u * f u := by
    calc
      _ = ∑ v, (ctx v * (if v ∈ out then f v else 0) + ∑ u, ctx v * edge v u * f u) := by
        apply Finset.sum_congr rfl
        intro v _
        conv => lhs; rw [hf v]
        simp only [mul_add, Finset.mul_sum, mul_assoc]
      _ = _ := by
        rw [Finset.sum_add_distrib]
        simp only [mul_ite, mul_zero, ← Finset.sum_filter]
        simp
  have h₂ : (∑ u, ctx u * f u) = f root + ∑ v, ∑ u, ctx v * edge v u * f u := by
    calc
      _ = ∑ u, ((if root = u then 1 else 0) * f u + ∑ v, ctx v * edge v u * f u) := by
        apply Finset.sum_congr rfl
        intro u _
        conv => lhs; rw [hc u]
        rw [add_mul, Finset.sum_mul]
      _ = _ := by
        rw [Finset.sum_add_distrib, Finset.sum_comm (f := fun u v => ctx v * edge v u * f u)]
        simp only [ite_mul, one_mul, zero_mul, Finset.sum_ite_eq, Finset.mem_univ, if_true]
  exact add_right_cancel (h₂.symm.trans h₁)

variable {A E : Type*} [Fintype A]

/-- Chord estimate for one draw. "seen" indexes the previously touched fine
blocks. The bound remains valid if some blocks overlap or are empty. -/
theorem step_bound {B : Type*} [DecidableEq A]
    (p b price : A → ℝ) (ρ M slope : ℝ)
    (m w : ℕ) (seen : Finset B) (block : B → Finset A)
    (hρ : 0 ≤ ρ) (hs : 0 ≤ slope)
    (hp : ∀ x, 0 ≤ p x ∧ p x ≤ ρ) (hpone : ∑ x, p x = 1)
    (hb : ∀ x, 0 ≤ b x) (hmass : ∑ x, b x ≤ M)
    (hn : seen.card ≤ m) (hw : ∀ j ∈ seen, (block j).card ≤ w)
    (hchord : ∀ x, price x ≤ 1 + slope * (b x +
      if x ∈ seen.biUnion block then 2 else 0)) :
    (∑ x, p x * price x) ≤ 1 + slope * ρ * (M + 2 * m * w) := by
  have hu : ((seen.biUnion block).card : ℝ) ≤ (m : ℝ) * w := by
    exact_mod_cast (Finset.card_biUnion_le_card_mul seen block w hw).trans
      (Nat.mul_le_mul_right w hn)
  have hcount : (∑ x : A, if x ∈ seen.biUnion block then (2:ℝ) else 0) ≤
      2 * (m : ℝ) * w := by
    rw [← Finset.sum_filter]
    have heq : Finset.univ.filter (fun x => x ∈ seen.biUnion block) = seen.biUnion block := by
      ext x
      simp
    rw [heq, Finset.sum_const, nsmul_eq_mul]
    linarith only [hu]
  calc
    _ ≤ ∑ x, (p x + slope * ρ * (b x + if x ∈ seen.biUnion block then 2 else 0)) := by
      apply Finset.sum_le_sum
      intro x _
      let v := b x + if x ∈ seen.biUnion block then 2 else 0
      have hv : 0 ≤ v := by
        unfold v
        exact add_nonneg (hb x) (by split <;> norm_num)
      calc
        _ ≤ p x * (1 + slope * v) := mul_le_mul_of_nonneg_left (hchord x) (hp x).1
        _ = p x + slope * p x * v := by ring
        _ ≤ _ := add_le_add_left
          (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hp x).2 hs) hv) _
    _ ≤ _ := by
      rw [Finset.sum_add_distrib, hpone, ← Finset.mul_sum, Finset.sum_add_distrib]
      exact add_le_add_left
        (mul_le_mul_of_nonneg_left (add_le_add hmass hcount) (mul_nonneg hs hρ)) _

/-- The price can depend on the whole list of earlier draws. -/
noncomputable def moment (p : E → A → ℝ) (price : List A → E → A → ℝ)
    (past : List A) : List E → ℝ
  | [] => 1
  | e :: rest => ∑ x, p e x * price past e x * moment p price (x :: past) rest

theorem iterate (p : E → A → ℝ) (price : List A → E → A → ℝ)
    (m : ℕ) (q : ℝ) (hq : 0 ≤ q)
    (hp : ∀ e x, 0 ≤ p e x) (hcost : ∀ past e x, 0 ≤ price past e x)
    (hstep : ∀ past : List A, past.length < m → ∀ e, (∑ x, p e x * price past e x) ≤ q)
    (past : List A) (es : List E) (hlen : past.length + es.length ≤ m) :
    moment p price past es ≤ q ^ es.length := by
  induction es generalizing past with
  | nil => simp [moment]
  | cons e es ih =>
    simp only [moment, List.length_cons]
    calc
      _ ≤ ∑ x, p e x * price past e x * q ^ es.length := by
        apply Finset.sum_le_sum
        intro x _
        apply mul_le_mul_of_nonneg_left (ih (x :: past) ?_)
          (mul_nonneg (hp e x) (hcost past e x))
        simp only [List.length_cons] at hlen ⊢
        omega
      _ ≤ _ := by
        rw [← Finset.sum_mul, pow_succ']
        apply mul_le_mul_of_nonneg_right (hstep past ?_ e) (pow_nonneg hq _)
        simp only [List.length_cons] at hlen
        omega

#print axioms cut_identity
#print axioms step_bound
#print axioms iterate
end DenseCharge
