import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Cancellation and factor accounting inside the fixed subset cube.
   The spectral estimates and the existence of the masks are separate inputs. -/
namespace MixtureDescent
open Finset

/-- The two disjointness masks with the pin force both implications of
    the product. Inserting the complementary product forces its reading. -/
theorem productReading (c x y z nz xz yz xnz ynz xy : ℝ)
    (opp : z + nz = c) (impX : xz = z) (impY : yz = z)
    (splitX : xz + xnz = x) (splitY : yz + ynz = y)
    (triple : c - x - y - nz + xy + xnz + ynz = 0) : xy = z := by
  linarith

theorem complementMasks (c u uv unv : ℝ) (split : uv + unv = u) :
    (c - u) + unv = c - uv := by linarith

variable {I : Type} [Fintype I]

noncomputable def pay (w c f : ℝ) : ℝ :=
  if w < 0 then |w| * f else |w| * (c - f)

noncomputable def plus (w : ℝ) : ℝ := if w < 0 then 0 else w

theorem cancelOne (w c f : ℝ) :
    w * f + pay w c f = plus w * c := by
  by_cases h : w < 0
  · simp only [pay, plus, if_pos h, abs_of_neg h]
    ring
  · simp only [pay, plus, if_neg h, abs_of_nonneg (le_of_not_gt h)]
    ring

theorem cancelAll (a c err : ℝ) (w f : I → ℝ) :
    (a * c + (∑ i, w i * f i) + err) + (∑ i, pay (w i) c (f i)) =
      (a + ∑ i, plus (w i)) * c + err := by
  have h := sum_congr (s₁ := univ) rfl (fun i _ => cancelOne (w i) c (f i))
  rw [sum_add_distrib, ← sum_mul] at h
  rw [add_mul]
  linarith

theorem payMass (w size : I → ℝ) (hsize : ∀ i, size i ≤ 2)
    (hw : ∑ i, |w i| ≤ 1/4) :
    1 + ∑ i, |w i| * size i ≤ (3:ℝ)/2 := by
  have h := sum_le_sum (s := univ) (fun i _ =>
    mul_le_mul_of_nonneg_left (hsize i) (abs_nonneg (w i)))
  rw [← sum_mul] at h
  linarith

/-- The actual optimizer may vary with the row. Only the two extreme
    columns of the fixed function c need be retained as group choices. -/
theorem twoColumns {Z : Type} (c T : Z → ℝ) (lo hi z : Z)
    (hlo : ∀ y, c lo ≤ c y) (hhi : ∀ y, c y ≤ c hi)
    (hz : T z = 0) (A tol : ℝ) (w : I → ℝ)
    (f : Z → Z → I → ℝ) (E : Z → Z → ℝ)
    (bound : ∀ x y, E x y ≤ tol)
    (reading : ∀ x y, T x - T y =
      (A * (c x - c y) + (∑ i, w i * f x y i) + E x y) +
      (∑ i, pay (w i) (c x - c y) (f x y i))) :
    T (if 0 ≤ A + ∑ i, plus (w i) then lo else hi) ≤ tol := by
  split
  next h =>
    have r := reading lo z
    rw [cancelAll, hz, sub_zero] at r
    have hsign := mul_nonpos_of_nonneg_of_nonpos h (sub_nonpos.mpr (hlo z))
    linarith [bound lo z]
  next h =>
    have r := reading hi z
    rw [cancelAll, hz, sub_zero] at r
    have hsign := mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h) (sub_nonneg.mpr (hhi z))
    linarith [bound hi z]

/-- Each error uses just two fixed columns F and 1-F. -/
theorem finishOne (w f : ℝ) :
    pay w 1 f + (plus w * f + plus (-w) * (1-f)) = |w| := by
  rcases lt_trichotomy w 0 with h|h|h
  · simp only [pay, plus, if_pos h, if_neg (not_lt.mpr (neg_nonneg.mpr h.le)), abs_of_neg h]
    ring
  · subst w
    simp [pay, plus]
  · simp only [pay, plus, if_neg (not_lt.mpr h.le), if_pos (neg_neg_of_pos h), abs_of_pos h]
    ring

/-- The two copies of the original dictionary are indexed by the two
    extreme columns. The extra factors work simultaneously for all rows. -/
theorem completion {J X R : Type} [Fintype J] (G : R → X → ℝ)
    (C : R → J → ℝ) (D : Bool → J → X → ℝ) (pick : R → Bool)
    (w : R → I → ℝ) (F : I → X → ℝ) (δ : R → ℝ) (η : ℝ)
    (hC : ∀ r j, 0 ≤ C r j) (hD : ∀ e j x, 0 ≤ D e j x)
    (hF : ∀ i x, 0 ≤ F i x ∧ F i x ≤ 1)
    (cap : ∀ r, δ r + ∑ i, |w r i| ≤ η)
    (paid : ∀ r x, (∑ j, C r j * D (pick r) j x) =
      G r x + (∑ i, pay (w r i) 1 (F i x)) + δ r) :
    ∃ (A : R → ((J ⊕ J) ⊕ (I ⊕ I) ⊕ Unit) → ℝ)
      (B : ((J ⊕ J) ⊕ (I ⊕ I) ⊕ Unit) → X → ℝ),
      (∀ r j, 0 ≤ A r j) ∧ (∀ j x, 0 ≤ B j x) ∧
      ∀ r x, (∑ j, A r j * B j x) = G r x + η := by
  let A : R → ((J ⊕ J) ⊕ (I ⊕ I) ⊕ Unit) → ℝ := fun r =>
    Sum.elim (Sum.elim (fun j => if pick r then C r j else 0)
        (fun j => if pick r then 0 else C r j))
      (Sum.elim (Sum.elim (fun i => plus (w r i)) (fun i => plus (-w r i)))
        (fun _ => η - (δ r + ∑ i, |w r i|)))
  let B : ((J ⊕ J) ⊕ (I ⊕ I) ⊕ Unit) → X → ℝ :=
    Sum.elim (Sum.elim (D true) (D false))
      (Sum.elim (Sum.elim F (fun i x => 1 - F i x)) (fun _ _ => 1))
  refine ⟨A, B, ?_, ?_, ?_⟩
  · intro r j
    have hplus : ∀ a : ℝ, 0 ≤ plus a := by
      intro a
      unfold plus
      split
      · exact le_rfl
      · exact le_of_not_gt (by assumption)
    rcases j with ((j|j)|((i|i)|u))
    · simp only [A, Sum.elim_inl]; split <;> first | exact hC _ _ | exact le_rfl
    · simp only [A, Sum.elim_inl, Sum.elim_inr]; split <;> first | exact hC _ _ | exact le_rfl
    · exact hplus _
    · exact hplus _
    · exact sub_nonneg.mpr (cap r)
  · intro j x
    rcases j with ((j|j)|((i|i)|u))
    · exact hD _ _ _
    · exact hD _ _ _
    · exact (hF _ _).1
    · exact sub_nonneg.mpr (hF _ _).2
    · exact zero_le_one
  · intro r x
    have h := sum_congr (s₁ := univ) rfl (fun i _ => finishOne (w r i) (F i x))
    simp only [sum_add_distrib] at h
    have hpaid := paid r x
    simp only [Fintype.sum_sum_type, A, B, Sum.elim_inl, Sum.elim_inr, Fintype.sum_unique,
      mul_one]
    cases hp : pick r <;> rw [hp] at hpaid <;> simp <;> linarith

#print axioms productReading
#print axioms complementMasks
#print axioms cancelAll
#print axioms payMass
#print axioms twoColumns
#print axioms completion
end MixtureDescent
