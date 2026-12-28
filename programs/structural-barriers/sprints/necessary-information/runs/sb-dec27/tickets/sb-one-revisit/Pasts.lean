import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.BooleanAlgebra
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Unfold from a gate with both outgoing edges. A leaf is labelled by
the set of table wires along that syntactic continuation. -/
namespace Revisit
open Finset

inductive Tree (W L : Type) where
  | leaf (value : L)
  | ask (wire : W) (children : Bool → Tree W L)

namespace Tree
variable {W L : Type} [DecidableEq W] [DecidableEq L]

def result : Tree W L → (W → Bool) → L
  | .leaf v, _ => v
  | .ask w f, y => (f (y w)).result y

def repeats : Tree W L → Finset W → (W → Bool) → ℕ
  | .leaf _, _, _ => 0
  | .ask w f, old, y =>
    (if w ∈ old then 1 else 0) + (f (y w)).repeats (insert w old) y

noncomputable def mass : Tree W L → L → ℝ
  | .leaf v, a => if v = a then 1 else 0
  | .ask _ f, a => ((f false).mass a + (f true).mass a) / 2

omit [DecidableEq W] in
lemma nonneg (T : Tree W L) (a : L) : 0 ≤ T.mass a := by
  induction T with
  | leaf v => simp only [mass]; split <;> norm_num
  | ask _ f ih =>
    rw [mass]
    exact div_nonneg (add_nonneg (ih _) (ih _)) (by norm_num)

omit [DecidableEq W] in
lemma total (T : Tree W L) (S : Finset L) : ∑ a ∈ S, T.mass a ≤ 1 := by
  induction T with
  | leaf v =>
    simp only [mass]
    rw [sum_ite_eq]
    split <;> norm_num
  | ask _ f ih =>
    simp only [mass, div_eq_mul_inv, ← sum_mul, sum_add_distrib]
    linarith only [ih false,ih true]

/-- Every assignment agreeing with the prescribed prefix has the indicated
label and uses at most k repeated tests. Only actual assignments appear. -/
def forces (T : Tree W L) (old : Finset W) (x : W → Bool) (k : ℕ) (a : L) : Prop :=
  ∀ y : W → Bool, (∀ w ∈ old, y w = x w) → T.result y = a ∧ T.repeats old y ≤ k

theorem share (T : Tree W L) (old : Finset W) (x : W → Bool) (k : ℕ) (a : L)
    (h : T.forces old x k a) : 1 ≤ (2:ℝ)^k * T.mass a := by
  induction T generalizing old x k with
  | leaf v =>
    have eq : v = a := (h x fun _ _ => rfl).1
    rw [mass,if_pos eq,mul_one]
    exact one_le_pow₀ (by norm_num)
  | ask w f ih =>
    rw [mass]
    by_cases hw : w ∈ old
    · have hk : 0 < k := by
        have first := (h x fun _ _ => rfl).2
        rw [repeats,if_pos hw] at first
        omega
      obtain ⟨k,rfl⟩ := Nat.exists_eq_succ_of_ne_zero hk.ne'
      have next : (f (x w)).forces (insert w old) x k a := by
        intro y hy
        obtain ⟨eq,bd⟩ := h y (fun u hu => hy u (mem_insert_of_mem hu))
        have hit := hy w (mem_insert_self _ _)
        rw [result,hit] at eq
        rw [repeats,if_pos hw,hit] at bd
        exact ⟨eq,by omega⟩
      have lower := ih (x w) (insert w old) x k next
      have step : (f (x w)).mass a ≤ (f false).mass a + (f true).mass a := by
        cases x w
        · exact le_add_of_nonneg_right (nonneg _ _)
        exact le_add_of_nonneg_left (nonneg _ _)
      refine lower.trans ((mul_le_mul_of_nonneg_left step (by positivity : 0 ≤ (2:ℝ)^k)).trans_eq ?_)
      rw [pow_succ]
      ring
    have next (b : Bool) : (f b).forces (insert w old) (Function.update x w b) k a := by
      intro y hy
      have hit : y w = b := by simpa using hy w (mem_insert_self _ _)
      have same (u) (hu : u ∈ old) : y u = x u := by
        have ne : u ≠ w := fun e => hw (e ▸ hu)
        rw [hy u (mem_insert_of_mem hu),Function.update_of_ne ne]
      obtain ⟨eq,bd⟩ := h y same
      rw [result,hit] at eq
      rw [repeats,if_neg hw,zero_add,hit] at bd
      exact ⟨eq,bd⟩
    have both (b : Bool) := ih b _ _ _ (next b)
    linarith only [both false,both true]

/-- Distinct previously read table sets require distinct complementary
labels from the same unfolded suffix. -/
theorem pasts {I : Type} [DecidableEq I] [Fintype I]
    (T : Tree W (Finset I)) (P : Finset (Finset I)) (k : ℕ)
    (h : ∀ R ∈ P, ∃ old x, T.forces old x k Rᶜ) : P.card ≤ 2^k := by
  have bound (R) (hr : R ∈ P) : 1 ≤ (2:ℝ)^k * T.mass Rᶜ := by
    obtain ⟨old,x,ok⟩ := h R hr
    exact share _ _ _ _ _ ok
  have lower := sum_le_sum bound
  rw [sum_const, nsmul_eq_mul, mul_one, ← mul_sum] at lower
  have upper := T.total (P.image (fun R => Rᶜ))
  rw [sum_image] at upper
  · have le := lower.trans (mul_le_of_le_one_right (by positivity) upper)
    exact_mod_cast le
  intro R _ S _ eq
  simpa using congrArg (fun A : Finset I => Aᶜ) eq

#print axioms share
#print axioms pasts
end Tree
end Revisit
