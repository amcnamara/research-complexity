import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Mixed differences on a sparse slice. In the application X is the swap
cube, e changes the selected coordinate, and J indexes all other swaps. -/
namespace SignSlices
open Finset

theorem avoid {X : Type*} [Fintype X] (T : Finset X)
    (small : 4*T.card < Fintype.card X) (e b : Equiv.Perm X) :
    ∃ x, x ∉ T ∧ e x ∉ T ∧ b x ∉ T ∧ e (b x) ∉ T := by
  classical
  let U := T ∪ T.map e.symm.toEmbedding
  let V := U ∪ U.map b.symm.toEmbedding
  have half : U.card ≤ T.card + T.card := by
    simpa using Finset.card_union_le T (T.map e.symm.toEmbedding)
  have all : V.card ≤ U.card + U.card := by
    simpa using Finset.card_union_le U (U.map b.symm.toEmbedding)
  have ex : ∃ x : X, x ∉ V := by
    by_contra! h
    have sub : (univ : Finset X) ⊆ V := fun x _ => h x
    have c := Finset.card_le_card sub
    rw [card_univ] at c
    omega
  obtain ⟨x, hx⟩ := ex
  refine ⟨x, ?_⟩
  simpa only [V, U, Finset.mem_union, Finset.mem_map_equiv,
    Equiv.symm_symm, not_or, and_assoc] using hx

/-- A bounded function on the zero set has bounded normalized difference
along any edge in that set. For a quadratic polynomial the difference
times the sign of the varying coordinate, divided by two, is affine. -/
theorem sparse_singleton {X J : Type*} [Fintype X] [Fintype J]
    (T : Finset X) (small : 4*T.card < Fintype.card X)
    (e : Equiv.Perm X) (flip : J → Equiv.Perm X)
    (χ : X → ℝ) (s : J → X → ℝ)
    (unit : ∀ x, |χ x| = 1) (sign : ∀ j x, |s j x| = 1)
    (neg : ∀ j x, s j (flip j x) = -s j x)
    (other : ∀ j k, k ≠ j → ∀ x, s k (flip j x) = s k x)
    (P : X → ℝ) (a η : ℝ) (c : J → ℝ)
    (edge : ∀ x, χ x * (P x - P (e x)) = 2 * (a + ∑ j, c j * s j x))
    (outside : ∀ x ∉ T, |P x| ≤ η) :
    |a| ≤ ((Fintype.card J : ℝ)+1) * η := by
  classical
  have bd : ∀ x ∉ T, e x ∉ T → |a + ∑ j, c j * s j x| ≤ η := by
    intro x hx he
    have h := congrArg abs (edge x)
    rw [abs_mul, unit, one_mul, abs_mul, abs_of_pos (by norm_num : (0:ℝ)<2)] at h
    linarith [abs_sub (P x) (P (e x)), outside x hx, outside (e x) he]
  have mix : ∀ j : J, |c j| ≤ η := by
    intro j
    obtain ⟨x, hx, he, hb, heb⟩ := avoid T small e (flip j)
    have h1 := abs_le.mp (bd x hx he)
    have h2 := abs_le.mp (bd (flip j x) hb heb)
    have erase : ∑ k ∈ univ.erase j, c k * s k (flip j x) =
        ∑ k ∈ univ.erase j, c k * s k x := by
      apply Finset.sum_congr rfl
      intro k hk
      rw [other j k (Finset.mem_erase.mp hk).1]
    rw [← Finset.sum_erase_add univ (fun k => c k * s k x) (mem_univ j)] at h1
    rw [← Finset.sum_erase_add univ (fun k => c k * s k (flip j x)) (mem_univ j),
        neg, erase] at h2
    have bound : |c j * s j x| ≤ η := abs_le.mpr (by constructor <;> linarith)
    rwa [abs_mul, sign, mul_one] at bound
  obtain ⟨x, hx, he, _⟩ := avoid T small e (Equiv.refl X)
  have sumBd : |∑ j, c j * s j x| ≤ (Fintype.card J : ℝ)*η := by
    apply le_trans (Finset.abs_sum_le_sum_abs _ _)
    have b := Finset.sum_le_card_nsmul univ (fun j => |c j * s j x|) η
      (fun j _ => by simpa only [abs_mul, sign, mul_one] using mix j)
    rwa [card_univ, nsmul_eq_mul] at b
  have left := abs_le.mp (bd x hx he)
  have right := abs_le.mp sumBd
  exact abs_le.mpr (by constructor <;> linarith)

#print axioms avoid
#print axioms sparse_singleton
end SignSlices
