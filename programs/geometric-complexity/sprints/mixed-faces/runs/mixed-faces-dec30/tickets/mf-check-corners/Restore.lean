import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Finset

namespace CornerCheck
variable {I : Type} [Fintype I]

/-- All signed inequalities describe exactly the absolute budget. -/
theorem signs (a : I → ℝ) (c : ℝ) :
    (∀ h : I → Bool, 0 ≤ c + ∑ i, if h i then a i else -a i) ↔
    ∑ i, |a i| ≤ c := by
  constructor
  · intro all
    have worst (i : I) : (if decide (a i ≤ 0) then a i else -a i) = -|a i| := by
      by_cases h : a i ≤ 0
      · simp [h, abs_of_nonpos h]
      · simp [h, abs_of_pos (lt_of_not_ge h)]
    have h := all fun i => decide (a i ≤ 0)
    simp_rw [worst, Finset.sum_neg_distrib] at h
    linarith
  intro h u
  have b : ∑ i, -|a i| ≤ ∑ i, if u i then a i else -a i := by
    apply sum_le_sum
    intro i _
    split
    · exact neg_le.mp (neg_le_abs _)
    · exact neg_le_neg (le_abs_self _)
  rw [Finset.sum_neg_distrib] at b
  linarith

/-- Choose a minimum separately in each coordinate. The constant
    residual costs no extra factor. -/
theorem literals [Nonempty I] (a : I → Bool → ℝ) (c : ℝ)
    (valid : ∀ w : I → Bool, 0 ≤ c + ∑ i, a i (w i)) :
    ∃ b : I → Bool → ℝ, (∀ i x, 0 ≤ b i x) ∧
      ∀ w : I → Bool, (∑ i, b i (w i)) = c + ∑ i, a i (w i) := by
  classical
  obtain ⟨i₀⟩ := ‹Nonempty I›
  let v : I → Bool := fun i => decide (a i true ≤ a i false)
  let d := c + ∑ i, a i (v i)
  refine ⟨fun i x => a i x - a i (v i) + if i = i₀ then d else 0, ?_, ?_⟩
  · intro i x
    apply add_nonneg
    · apply sub_nonneg.mpr
      by_cases h : a i true ≤ a i false
      · cases x <;> simp [v, h]
      · cases x <;> simp [v, h, (lt_of_not_ge h).le]
    · split
      · exact valid v
      · exact le_rfl
  intro w
  simp only [sum_add_distrib, sum_sub_distrib, Finset.sum_ite_eq', mem_univ,
    if_true, d]
  ring

def Factors {R C : Type} (M : R → C → ℝ) (B : Type) [Fintype B] :=
  ∃ (f : R → B → ℝ) (g : C → B → ℝ),
    (∀ r i, 0 ≤ f r i) ∧ (∀ c i, 0 ≤ g c i) ∧
    (∀ r c, ∑ i, f r i * g c i = M r c)

/-- Keep all rows. The tag is none on retained columns and chooses
    one omitted part on each missing column. Each row on a part extends
    to a nonnegative affine function of the complete opposite cube.
    A part need not itself contain every word. -/
theorem restore {R C J B : Type} [Fintype J] [Fintype B] [Nonempty I]
    (M : R → C → ℝ) (tag : C → Option J) (word : C → I → Bool)
    (old : Factors (fun r (c : {c // tag c = none}) => M r c.val) B)
    (a : R → J → I → Bool → ℝ) (d : R → J → ℝ)
    (valid : ∀ r j (w : I → Bool), 0 ≤ d r j + ∑ i, a r j i (w i))
    (eq : ∀ r c j, tag c = some j → M r c = d r j + ∑ i, a r j i (word c i)) :
    Factors M (B ⊕ (J × I × Bool)) := by
  classical
  obtain ⟨f, g, pf, pg, oldEq⟩ := old
  choose b pos exactB using fun r j => literals (a r j) (d r j) (valid r j)
  let F (r : R) := Sum.elim (f r) (fun t : J × I × Bool => b r t.1 t.2.1 t.2.2)
  let G (c : C) := Sum.elim (fun i => if h : tag c = none then g ⟨c,h⟩ i else 0)
    (fun t : J × I × Bool => if tag c = some t.1 ∧ word c t.2.1 = t.2.2 then (1:ℝ) else 0)
  refine ⟨F, G, ?_, ?_, ?_⟩
  · rintro r (i | ⟨j, i, x⟩)
    · exact pf r i
    · exact pos r j i x
  · rintro c (i | ⟨j, i, x⟩)
    · simp only [G, Sum.elim_inl]
      split
      · exact pg _ _
      · exact le_rfl
    · simp only [G, Sum.elim_inr]
      split <;> norm_num
  intro r c
  rw [Fintype.sum_sum_type]
  cases e : tag c with
  | none =>
    simpa [G, F, e] using oldEq r ⟨c, e⟩
  | some j =>
    have cut (k : J) : (∑ t : I × Bool, b r k t.1 t.2 *
        (if j = k ∧ word c t.1 = t.2 then (1:ℝ) else 0)) =
        if j = k then ∑ i, b r k i (word c i) else 0 := by
      by_cases h : j = k
      · simp [Fintype.sum_prod_type, h]
      · simp [h]
    simp only [Fintype.sum_prod_type (α₁ := J), F, G, Sum.elim_inl, Sum.elim_inr,
      e, reduceCtorEq, ↓reduceDIte, mul_zero, sum_const_zero, zero_add, Option.some.injEq, cut,
      Fintype.sum_ite_eq]
    exact (exactB r j (word c)).trans (eq r c j e).symm

#print axioms signs
#print axioms restore
end CornerCheck
