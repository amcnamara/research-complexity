import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Simultaneous enlargement. Lists may depend on the entire observed
tuple. Unprocessed columns are charged at full alphabet size. -/

noncomputable section
open Finset
namespace Grouped
variable {I J : Type} [DecidableEq I] [DecidableEq J] [Fintype I] [Fintype J]
abbrev Row (J I : Type) := (J → Finset I) × (J → I)

def view (x : Row J I) (j : J) := insert (x.2 j) (x.1 j)
def enlarge (D : Finset J) (x : Row J I) (j : J) :=
  if j ∈ D then x.1 j else view x j

/-- To invert enlargement, give the exceptional symbols and the list
rank of every remaining symbol. This does not presume independent lists. -/
theorem multiplicity (D : Finset J) (A : Finset (Row J I))
    (L : (J → Finset I) → J → Finset I) (C : ℕ) (pos : 0 < C)
    (cap : ∀ g j, (L g j).card ≤ C)
    (fresh : ∀ x ∈ A, ∀ j, x.2 j ∉ x.1 j)
    (hits : ∀ x ∈ A, ∀ j ∉ D, x.2 j ∈ L (view x) j)
    (same : ∀ x ∈ A, ∀ y ∈ A, enlarge D x = enlarge D y) :
    A.card ≤ Fintype.card I ^ D.card * C ^ Dᶜ.card := by
  have embeds (g : J → Finset I) (j : J) : Nonempty (↥(L g j) ↪ Fin C) :=
    Function.Embedding.nonempty_of_card_le (by simpa using cap g j)
  let rank (g : J → Finset I) (j : J) (i : I) : Fin C :=
    if h : i ∈ L g j then (embeds g j).some ⟨i,h⟩ else ⟨0,pos⟩
  let code (x : ↥A) : (↥D → I) × (↥Dᶜ → Fin C) :=
    (fun j => x.val.2 j, fun j => rank (view x.val) j (x.val.2 j))
  have inj : Function.Injective code := by
    rintro ⟨x,hx⟩ ⟨y,hy⟩ eq
    have exc (j : J) (hj : j ∈ D) : x.2 j = y.2 j :=
      congrFun (congrArg Prod.fst eq) ⟨j,hj⟩
    have full : view x = view y := by
      funext j
      have e := congrFun (same x hx y hy) j
      by_cases d : j ∈ D
      · simp only [enlarge, if_pos d] at e
        rw [view, view, e, exc j d]
      · simpa only [enlarge, if_neg d] using e
    have sym : x.2 = y.2 := by
      funext j
      by_cases d : j ∈ D
      · exact exc j d
      have h : rank (view x) j (x.2 j) = rank (view y) j (y.2 j) :=
        congrFun (congrArg Prod.snd eq) ⟨j,mem_compl.mpr d⟩
      have a := hits x hx j d
      rw [full] at h a
      simp only [rank, dif_pos a, dif_pos (hits y hy j d)] at h
      exact congrArg Subtype.val ((embeds (view y) j).some.injective h)
    apply Subtype.ext
    refine Prod.ext ?_ sym
    funext j
    have e := congrArg (fun U : Finset I => U.erase (x.2 j)) (congrFun full j)
    have hy' := fresh y hy j
    rw [← sym] at hy'
    simpa only [view, ← sym, erase_insert (fresh x hx j), erase_insert hy'] using e
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin, Fintype.card_coe]
    using Fintype.card_le_of_injective code inj

/-- Unnormalized joint charge given the two pointwise posterior bounds. -/
theorem charge (D : Finset J) (A : Finset (Row J I)) (T : Finset (J → Finset I))
    (L : (J → Finset I) → J → Finset I) (C : ℕ) (pos : 0 < C)
    (cap : ∀ g j, (L g j).card ≤ C)
    (fresh : ∀ x ∈ A, ∀ j, x.2 j ∉ x.1 j)
    (hits : ∀ x ∈ A, ∀ j ∉ D, x.2 j ∈ L (view x) j)
    (out : ∀ x ∈ A, enlarge D x ∈ T)
    (W : (J → Finset I) → ℝ) (hW : ∀ y, 0 ≤ W y)
    (mass : Row J I → ℝ) (τ : ℝ) (ht : 0 ≤ τ)
    (seq : ∀ x ∈ A, mass x ≤ τ ^ Dᶜ.card * W x.1)
    (marg : ∀ x ∈ A, W x.1 ≤ 2 * W (enlarge D x)) :
    ∑ x ∈ A, mass x ≤
      2 * (Fintype.card I : ℝ) ^ D.card * (C * τ) ^ Dᶜ.card * ∑ y ∈ T, W y := by
  rw [← sum_fiberwise_of_maps_to out mass, mul_sum]
  refine sum_le_sum fun y _ => ?_
  let F := A.filter fun x => enlarge D x = y
  have sub {x} (h : x ∈ F) := (mem_filter.mp h).1
  have tgt {x} (h : x ∈ F) := (mem_filter.mp h).2
  have num := multiplicity D F L C pos cap (fun x h => fresh x (sub h))
    (fun x h => hits x (sub h)) (fun _ hx _ hz => (tgt hx).trans (tgt hz).symm)
  have cast : (F.card : ℝ) ≤ (Fintype.card I : ℝ) ^ D.card * C ^ Dᶜ.card := by
    exact_mod_cast num
  have w := hW y
  calc
    _ ≤ ∑ _x ∈ F, τ ^ Dᶜ.card * (2 * W y) := by
      refine sum_le_sum fun x h => (seq x (sub h)).trans ?_
      have t := marg x (sub h)
      rw [tgt h] at t
      exact mul_le_mul_of_nonneg_left t (by positivity)
    _ = (F.card : ℝ) * (τ ^ Dᶜ.card * (2 * W y)) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ((Fintype.card I : ℝ) ^ D.card * C ^ Dᶜ.card) *
        (τ ^ Dᶜ.card * (2 * W y)) := mul_le_mul_of_nonneg_right cast (by positivity)
    _ = _ := by rw [mul_pow]; ring

#print axioms multiplicity
#print axioms charge
end Grouped
